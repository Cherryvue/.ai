#!/usr/bin/env python3
"""Project onboarding and process-enforced Codex planner/implementer workflow."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import datetime as dt
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time
import tomllib
import uuid

EXIT_ARGS, EXIT_ENV = 10, 20
EXIT_LOCK = 21
EXIT_PLANNER, EXIT_SCHEMA, EXIT_BLOCKED = 30, 31, 32
EXIT_IMPLEMENTER, EXIT_REPORT, EXIT_IMPLEMENTER_BLOCKED, EXIT_VALIDATION, EXIT_APPLY = 40, 41, 42, 50, 60
PLANNER_MODEL, PLANNER_EFFORT = "gpt-6.2-sol", "medium"
IMPLEMENTER_MODEL, IMPLEMENTER_EFFORT = "gpt-6.2-sol", "medium"
BEGIN, END = "<!-- BEGIN CODEX TWO-STAGE PROJECT -->", "<!-- END CODEX TWO-STAGE PROJECT -->"
POLICY_BACKUP_DIRECTORY = "policy-v13"
# The portable archive stays inside the instruction package until restored.
SHARED_INSTRUCTIONS = Path(
    os.environ.get("CODEX_SHARED_AI_ROOT", str(Path(__file__).resolve().parents[2]))
).expanduser()
TASK_LABEL = "Codex: Two-stage implementation"
ACTIVE_STATUSES = {"planning", "implementing", "validating"}
FINAL_STATUSES = {"complete", "blocked", "failed", "interrupted"}


class TwoStageError(Exception):
    def __init__(self, message: str, code: int = EXIT_ENV):
        super().__init__(message); self.code = code


class FailedValidationCommand(TwoStageError):
    def __init__(self, record: dict):
        super().__init__(f"Final validation failed: {record['command']}", EXIT_VALIDATION)
        self.record = record


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def atomic_text(path: Path, value: str, mode: int | None = None) -> None:
    effective_mode=mode if mode is not None else (stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o644)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix=".two-stage.", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(value); handle.flush(); os.fsync(handle.fileno())
        os.chmod(name, effective_mode)
        os.replace(name, path)
    finally:
        if os.path.exists(name): os.unlink(name)


def asset(root: Path, group: str, name: str) -> Path:
    nested = root / group / name
    return nested if nested.exists() else root / name


def run_cmd(args: list[str], *, cwd: Path | None = None, check: bool = True,
            input_text: str | None = None, timeout: int | None = None,
            stdout=None, stderr=None, env=None) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(args, cwd=cwd, check=check, text=True, input=input_text,
                              timeout=timeout, stdout=stdout, stderr=stderr, env=env)
    except subprocess.TimeoutExpired as exc:
        raise TwoStageError(f"Command timed out after {timeout}s: {' '.join(args)}", EXIT_VALIDATION) from exc
    except subprocess.CalledProcessError as exc:
        raise TwoStageError(f"Command failed ({exc.returncode}): {' '.join(args)}", EXIT_ENV) from exc


def repo_root(raw: str) -> Path:
    result = run_cmd(["git", "-C", raw, "rev-parse", "--show-toplevel"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return Path(result.stdout.strip()).resolve()


class ProjectScope:
    def __init__(self, source: Path, contract: dict):
        self.source, self.contract = source, contract


class WorkspaceScope:
    def __init__(self, root: Path, projects: tuple[ProjectScope, ...]):
        self.root, self.projects = root, projects


def is_repo(path: Path) -> bool:
    """True for a Git worktree, including linked worktrees and submodules."""
    result = subprocess.run(["git", "-C", str(path), "rev-parse", "--show-toplevel"], text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.returncode == 0 and Path(result.stdout.strip()).resolve() == path.resolve()


def under(path: Path, parent: Path) -> bool:
    try: path.resolve().relative_to(parent.resolve()); return True
    except ValueError: return False


def discover_repositories(workspace: Path) -> list[Path]:
    """Find nested repositories without traversing symlinks or common caches."""
    ignored = {".git", ".codex", "node_modules", ".venv", "venv", ".cache", "dist", "build"}
    found: set[Path] = set()
    for current, dirs, _files in os.walk(workspace, followlinks=False):
        here = Path(current)
        dirs[:] = sorted(d for d in dirs if d not in ignored and not (here / d).is_symlink())
        dotgit = here / ".git"
        if dotgit.is_dir() or dotgit.is_file():
            if is_repo(here): found.add(here.resolve())
    return sorted(found)


def resolve_scope(workspace_arg: str | None, repo_args: list[str] | None) -> WorkspaceScope:
    explicit_repos = repo_args or []
    if workspace_arg:
        workspace = Path(workspace_arg).resolve()
        if not workspace.is_dir(): raise TwoStageError(f"Workspace does not exist: {workspace}", EXIT_ARGS)
    elif explicit_repos:
        first = Path(explicit_repos[0]).resolve()
        if not first.exists(): raise TwoStageError(f"Repository does not exist: {first}", EXIT_ARGS)
        # The nearest parent carrying workspace guidance is the implicit workspace.
        workspace = next((p for p in (first, *first.parents) if (p / ".ai").is_dir()), repo_root(str(first)))
    else:
        cwd = Path.cwd().resolve()
        try: workspace = repo_root(str(cwd))
        except TwoStageError: workspace = cwd
    if explicit_repos:
        roots=[]
        for raw in explicit_repos:
            root=repo_root(raw)
            if not under(root, workspace): raise TwoStageError(f"Selected repository is outside workspace: {root}", EXIT_ARGS)
            roots.append(root)
        if len(set(roots)) != len(roots): raise TwoStageError("Duplicate repository selection", EXIT_ARGS)
    else:
        roots = discover_repositories(workspace)
    if not roots: raise TwoStageError(f"No Git repositories found below workspace: {workspace}", EXIT_ENV)
    projects=[]
    for root in sorted(roots): projects.append(ProjectScope(root, read_contract(root)))
    return WorkspaceScope(workspace, tuple(projects))


def ai_files(root: Path, *, directory: Path | None = None) -> list[Path]:
    directory = root / ".ai" if directory is None else directory
    if not directory.exists(): return []
    if not directory.is_dir() or directory.is_symlink(): raise TwoStageError(f"Unsafe .ai directory: {directory}", EXIT_ENV)
    directory = directory.resolve()
    files=[]
    for current, dirs, names in os.walk(directory, followlinks=False):
        base=Path(current); dirs[:] = sorted(d for d in dirs if d not in {".git", "__pycache__"} and not (base/d).is_symlink()
                         and not (base == directory and d == POLICY_BACKUP_DIRECTORY))
        for name in sorted(names):
            path=base/name
            if name == ".git" or (base == directory and name == POLICY_BACKUP_DIRECTORY):
                continue
            if path.is_symlink() or not path.is_file(): raise TwoStageError(f"Unsafe .ai file: {path}", EXIT_ENV)
            try: raw=path.read_bytes(); raw.decode("utf-8")
            except (OSError, UnicodeDecodeError): raise TwoStageError(f"Unreadable or non-UTF-8 .ai file: {path}", EXIT_ENV)
            files.append(path.resolve())
    if directory / "agent.md" in files and directory / "project.md" not in files:
        raise TwoStageError(f"Mandatory routed project instruction unavailable: {directory/'project.md'}", EXIT_ENV)
    return sorted(files, key=lambda p: (p.name != "agent.md", str(p.relative_to(directory.resolve()))))


def context_manifest(scope: WorkspaceScope, targets: dict[Path, Path] | None = None,
                     package: Path | None = None) -> dict:
    targets=targets or {}
    # A repository which is itself the workspace owns its .ai layer once.
    workspace_ai=[] if any(p.source == scope.root for p in scope.projects) else ai_files(scope.root)
    entries=[]
    instruction_layers = []

    def add_layer(directory: Path, paths: list[Path]) -> None:
        directory = directory.resolve()
        if not paths:
            return
        router = directory / "agent.md"
        if router in paths:
            instruction_layers.append({"router": str(router), "project": str(directory / "project.md")})
        else:
            instruction_layers.append({"legacyFiles": [str(path) for path in paths]})

    add_layer(scope.root / ".ai", workspace_ai)
    for path in workspace_ai:
        entries.append({"path":str(path),"scope":"workspace","priority":0,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
    home = Path(os.environ.get("CODEX_HOME", Path.home()/".codex")); fallbacks=[]
    try:
        config=tomllib.loads((home/"config.toml").read_text())
        fallbacks=config.get("project_doc_fallback_filenames",[]) if isinstance(config.get("project_doc_fallback_filenames",[]),list) else []
    except (OSError,tomllib.TOMLDecodeError): pass
    def hashed(path: Path, scope_name: str, priority: int) -> dict:
        return {"path":str(path),"scope":scope_name,"priority":priority,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
    workspace_agents=[]
    if all(project.source != scope.root for project in scope.projects):
        for name in ("AGENTS.override.md", "AGENTS.md", *fallbacks):
            path = scope.root / name
            if path.is_file() and path.read_text(encoding="utf-8").strip():
                workspace_agents.append(hashed(path, "workspace-injected-agents", 0))
                break
    projects=[]; instruction_entries=list(workspace_agents)
    for project in scope.projects:
        target = targets.get(project.source, project.source)
        local = ai_files(target)
        add_layer(target / ".ai", local)
        project_entries=[]
        for path in local:
            item={"path":str(path),"scope":"repository","priority":1,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
            entries.append(item); project_entries.append(item)
        target_root = repo_root(str(target))
        instruction_dir = target
        if package is not None and under(package, project.source):
            instruction_dir = target / package.relative_to(project.source)
        native = [
            hashed(Path(raw), "repository-native-agents", 1)
            for raw in instruction_chain(target_root, instruction_dir, fallbacks)
        ]
        instruction_entries.extend(native)
        projects.append({"source":str(project.source),"target":str(targets.get(project.source,project.source)),
                         "relativePath":str(project.source.relative_to(scope.root)),"ai":project_entries,"agents":native})
    policy = SHARED_INSTRUCTIONS.resolve()
    shared = []
    if (home / "AGENTS.md").is_file() or (home / "AGENTS.override.md").is_file():
        for name in ("agent.md", "project.md"):
            path = policy / name
            if not path.is_file():
                raise TwoStageError(f"Mandatory shared instruction unavailable: {path}", EXIT_ENV)
        shared_paths = ai_files(policy.parent, directory=policy)
        if not any(layer.get("router") == str(policy / "agent.md") for layer in instruction_layers):
            add_layer(policy, shared_paths)
        shared = [hashed(path, "shared-package", 0) for path in shared_paths]
    return {"workspace":str(scope.root),"projects":projects,"aiFiles":entries,"sharedAiFiles":shared,
            "precedence":"Repository-local .ai rules override conflicting workspace .ai rules; both remain applicable. .ai cannot override AGENTS, system, developer, user, security, sandbox, or approval instructions.",
            "agentsFiles":list({entry["path"]:entry for entry in instruction_entries}.values()),
            "instructionLayers": instruction_layers, "immutable":True}


def preflight_manifest(task: str, scope: WorkspaceScope, statuses: dict[Path, str],
                       package: str | None, constraints: list[str]) -> dict:
    """Record the compact boundary shared by both stages."""
    candidates=[]
    for raw in re.findall(r"(?:^|\s)(/?[\w.-]+(?:/[\w.-]+)+)", task):
        path=(scope.root/raw).resolve() if not raw.startswith("/") else Path(raw).resolve()
        if path.exists() and any(under(path, p.source) or path == p.source for p in scope.projects):
            candidates.append(str(path))
    indicated = None
    if package is not None:
        indicated = (scope.root / package).resolve()
        if not indicated.is_dir() or not any(
            indicated == project.source or under(indicated, project.source) for project in scope.projects
        ):
            raise TwoStageError("--package must be a directory in a selected repository", EXIT_ARGS)
    repositories = []
    for project in scope.projects:
        lines = statuses[project.source].splitlines()
        repositories.append({
            "path": str(project.source),
            "status": lines[:30],
            "omittedStatusEntries": max(0, len(lines) - 30),
        })
    return {
        "requestFile": "task.txt",
        "workspace": str(scope.root),
        "repositories": repositories,
        "indicatedPackage": str(indicated) if indicated is not None else None,
        "expectedTargetPaths": sorted(set(candidates)),
        "requiredValidationCommands": list(dict.fromkeys(
            command for project in scope.projects for command in project.contract["validation"]["required_commands"]
        )),
        "laterConstraints": constraints,
        "immutable": True,
    }


def write_context(runtime: Path, task: str, scope: WorkspaceScope, statuses: dict[Path, str],
                  args, targets: dict[Path, Path] | None = None) -> dict:
    preflight = preflight_manifest(task, scope, statuses, args.package, args.constraint)
    package = Path(preflight["indicatedPackage"]) if preflight["indicatedPackage"] else None
    manifest = context_manifest(scope, targets, package)
    preflight["instructions"] = {
        "agents": [item["path"] for item in manifest["agentsFiles"]],
        "layers": manifest["instructionLayers"],
        "precedence": manifest["precedence"],
    }
    atomic_text(runtime / "workspace-context.json", json.dumps(manifest, indent=2) + "\n")
    atomic_text(runtime / "preflight.json", json.dumps(preflight, indent=2) + "\n")
    return manifest


def instruction_note(runtime: Path) -> str:
    return (
        f"Read compact preflight and its applicable instruction paths at {runtime/'preflight.json'} "
        "before using tools on the task. Read the effective AGENTS chain "
        "and all mandatory delegated instruction files. For every applicable layer with an agent.md router, "
        "read the router and required project.md in full, then load only directly matching scopes. "
        "Follow the shared instruction package when global instructions require it. "
        "For a legacy layer without a router, follow its instruction files and the applicable AGENTS rules. "
        "Workspace rules apply to selected projects "
        "and direct conflicts are resolved by repository-local rules within that repository. "
        "Apply all laterConstraints in the preflight. Only selected repositories may be changed. "
        "Read named symbols and bounded excerpts. Keep complete logs locally and surface the first relevant failures."
    )


def stage_prompt(runtime: Path, task: str, approved_plan: str | None = None,
                 failure: dict | None = None) -> str:
    request = f"Original user request:\n<original-request>\n{task}\n</original-request>\n"
    common = (
        "Do not invoke codex-two-stage, spawn agents or delegate this stage. "
        + instruction_note(runtime)
        + " Use inherited cavemem/search only when prior decisions or failures could materially change the result. "
    )
    if approved_plan is None:
        return (
            f"You are the read-only planning stage. {request}{common} "
            "Own technical discovery. Name exact paths, symbols, existing patterns and direct consumers in evidenceMap. "
            "Aim for 200–400 words on medium work, 400–800 on large work and 800–1500 when risk warrants it. "
            "Include requiredValidationCommands from preflight verbatim in validationCommands. "
            "Use focusedChecks for implementer checks. Keep identical or equivalent checks out of both lists. "
            "Return only schema JSON. Do not modify files.\n"
        )
    repair = ""
    if failure is not None:
        repair = (
            "The wrapper's first final validation failed. Reuse this approved plan and correct the cause within scope. "
            f"Start from the failed command and these local log paths: {json.dumps(failure, ensure_ascii=False)}. "
            "Return blocked if the failure is environmental or requires a material plan change. "
        )
    return (
        f"You are the implementation stage. {request}Approved plan:\n<approved-plan>\n"
        f"{approved_plan}\n</approved-plan>\n{common} {repair}"
        "Confirm referenced evidence and worktree state. Reopen discovery only for missing, changed or contradicted evidence. "
        "Preserve unrelated work. Run and report the plan's focusedChecks. The wrapper independently runs "
        "validationCommands. Report only implementation checks and return only schema JSON.\n"
    )


def verify_context(manifest: dict) -> None:
    for item in [*manifest["aiFiles"], *manifest.get("sharedAiFiles", []), *manifest.get("agentsFiles",[])]:
        path=Path(item["path"])
        if not path.is_file() or path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest()!=item["sha256"]:
            raise TwoStageError(f"Instruction context changed during run: {path}", EXIT_ENV)


def immutable_inputs(runtime: Path, names: tuple[str, ...]) -> dict[Path, bytes]:
    return {runtime / name: (runtime / name).read_bytes() for name in names}


def verify_inputs(inputs: dict[Path, bytes]) -> None:
    for path, content in inputs.items():
        if not path.is_file() or path.is_symlink() or path.read_bytes() != content:
            raise TwoStageError(f"Two-stage input changed during run: {path}", EXIT_ENV)


def read_contract(repo: Path) -> dict:
    path = repo / ".codex/two-stage.toml"
    if not path.is_file():
        raise TwoStageError(f"Project contract is missing: {path}\nRun: codex-two-stage init --repo {repo}", EXIT_ENV)
    try: data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc: raise TwoStageError(f"Invalid project contract: {exc}") from exc
    expected_root={"schema_version","validation","retention"}
    if set(data)!=expected_root: raise TwoStageError("Contract root keys must be exactly: schema_version, validation, retention")
    if data.get("schema_version") != 1: raise TwoStageError("Unsupported two-stage contract schema_version (expected 1)")
    validation, retention = data.get("validation"), data.get("retention")
    if not isinstance(validation, dict) or not isinstance(retention, dict): raise TwoStageError("Contract requires [validation] and [retention]")
    if set(validation)!={"required_commands","shell","per_command_timeout_seconds","continue_on_failure","network"}: raise TwoStageError("Unknown or missing [validation] keys")
    if set(retention)!={"max_age_days","max_runs"}: raise TwoStageError("Unknown or missing [retention] keys")
    commands = validation.get("required_commands")
    if not isinstance(commands, list) or any(not isinstance(x, str) for x in commands): raise TwoStageError("validation.required_commands must be an array of strings")
    shell=validation.get("shell")
    if not isinstance(shell,str) or not Path(shell).is_absolute() or not Path(shell).is_file() or not os.access(shell,os.X_OK): raise TwoStageError("validation.shell must be an existing absolute executable")
    timeout = validation.get("per_command_timeout_seconds")
    if not isinstance(timeout, int) or isinstance(timeout, bool) or timeout < 1: raise TwoStageError("validation timeout must be a positive integer")
    if validation.get("continue_on_failure") is not False: raise TwoStageError("validation.continue_on_failure must be false")
    if validation.get("network") is not False: raise TwoStageError("validation.network must be false")
    for key in ("max_age_days", "max_runs"):
        if not isinstance(retention.get(key), int) or isinstance(retention[key], bool) or retention[key] < 1: raise TwoStageError(f"retention.{key} must be a positive integer")
    validate_commands(commands)
    return data


def validate_commands(commands: list[str]) -> None:
    if len(commands) > 20: raise TwoStageError("validationCommands must contain at most 20 commands", EXIT_SCHEMA)
    for command in commands:
        if not command.strip(): raise TwoStageError("validationCommands must not contain empty commands", EXIT_SCHEMA)
        if "\x00" in command: raise TwoStageError("validationCommands must not contain NUL", EXIT_SCHEMA)
        if len(command) > 4096: raise TwoStageError("A validation command exceeds 4096 characters", EXIT_SCHEMA)


def detect_commands(repo: Path) -> list[str]:
    commands: list[str] = []
    package = repo / "package.json"
    if package.is_file():
        try: scripts = json.loads(package.read_text()).get("scripts", {})
        except json.JSONDecodeError as exc: raise TwoStageError(f"Invalid package.json: {exc}") from exc
        manager=""
        declared=json.loads(package.read_text()).get("packageManager","")
        if (repo/"pnpm-lock.yaml").exists(): manager="pnpm"
        elif (repo/"yarn.lock").exists(): manager="yarn"
        elif (repo/"package-lock.json").exists() or (repo/"npm-shrinkwrap.json").exists(): manager="npm"
        elif (repo/"bun.lock").exists() or (repo/"bun.lockb").exists(): manager="bun"
        elif isinstance(declared,str) and declared.split("@",1)[0] in {"pnpm","yarn","npm","bun"}: manager=declared.split("@",1)[0]
        else: manager="npm"
        prefix={"pnpm":"pnpm ","yarn":"yarn ","npm":"npm run ","bun":"bun run "}[manager]
        for name in ("build-check", "lint", "typecheck", "test", "build"):
            if name in scripts: commands.append(prefix+name)
    pyproject=repo/"pyproject.toml"
    if pyproject.is_file():
        try: py=tomllib.loads(pyproject.read_text())
        except tomllib.TOMLDecodeError as exc: raise TwoStageError(f"Invalid pyproject.toml: {exc}") from exc
        tools=py.get("tool",{}) if isinstance(py.get("tool",{}),dict) else {}
        deps=json.dumps(py).lower()
        if "ruff" in tools or "ruff" in deps: commands.append("python -m ruff check .")
        if "mypy" in tools or "mypy" in deps: commands.append("python -m mypy .")
        if "pytest" in tools or "pytest" in deps: commands.append("python -m pytest")
    makefile = repo / "Makefile"
    if makefile.is_file():
        text = makefile.read_text(errors="replace")
        for target in ("build-check", "verify", "check", "lint", "test"):
            if re.search(rf"(?m)^{re.escape(target)}\s*:", text): commands.append(f"make {target}")
    return list(dict.fromkeys(commands))[:20]


def managed_agents_text(template: str, commands: list[str]) -> str:
    rendered = "\n".join(f"- `{command}`" for command in commands) or "- None detected; planner may add project-specific checks."
    return template.replace("{{VALIDATION_COMMANDS}}", rendered).strip() + "\n"


def merge_marked(existing: str, block: str) -> str:
    begins, ends = existing.count(BEGIN), existing.count(END)
    if begins != ends or begins > 1: raise TwoStageError("AGENTS.md has incomplete or duplicated two-stage project markers")
    if begins == 0: return existing.rstrip() + ("\n\n" if existing.strip() else "") + block
    start, end = existing.index(BEGIN), existing.index(END) + len(END)
    return existing[:start] + block.rstrip() + existing[end:]


def task_object() -> dict:
    return {"label": TASK_LABEL, "type": "shell", "command": "${env:HOME}/.local/bin/codex-two-stage",
            "args": ["run", "--workspace", "${workspaceFolder}", "${input:codexTask}"],
            "options": {"cwd": "${workspaceFolder}"}, "problemMatcher": [],
            "presentation": {"reveal": "always", "panel": "dedicated", "clear": True}}


def merge_tasks(path: Path) -> str:
    if not path.exists(): data = {"version": "2.0.0", "tasks": [], "inputs": []}
    else:
        raw = path.read_text(encoding="utf-8")
        try: data = json.loads(raw)
        except json.JSONDecodeError as exc: raise TwoStageError(f"{path} is not strict JSON (JSONC requires manual merge): {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("tasks", []), list) or not isinstance(data.get("inputs", []), list): raise TwoStageError(f"{path} has an unsupported shape")
    matches = [x for x in data.get("tasks", []) if isinstance(x, dict) and x.get("label") == TASK_LABEL]
    if matches and matches != [task_object()]: raise TwoStageError(f"VS Code task label collision: {TASK_LABEL}")
    if not matches: data.setdefault("tasks", []).append(task_object())
    wanted_input = {"id": "codexTask", "type": "promptString", "description": "Describe the implementation task"}
    inputs = [x for x in data.get("inputs", []) if isinstance(x, dict) and x.get("id") == "codexTask"]
    if inputs and inputs != [wanted_input]: raise TwoStageError("VS Code input id collision: codexTask")
    if not inputs: data.setdefault("inputs", []).append(wanted_input)
    data.setdefault("version", "2.0.0")
    return json.dumps(data, indent=2) + "\n"


def cmd_init(args, assets: Path) -> int:
    repo = repo_root(args.repo); contract_path = repo / ".codex/two-stage.toml"
    override=repo/"AGENTS.override.md"
    if override.is_file() and override.read_text().strip(): raise TwoStageError(f"Non-empty root override would hide AGENTS.md: {override}")
    detected=detect_commands(repo)
    if contract_path.exists():
        current_contract = read_contract(repo); commands=list(dict.fromkeys(current_contract["validation"]["required_commands"]+detected))
        v=current_contract["validation"]; r=current_contract["retention"]
        contract = f'schema_version = 1\n\n[validation]\nrequired_commands = {json.dumps(commands)}\nshell = {json.dumps(v["shell"])}\nper_command_timeout_seconds = {v["per_command_timeout_seconds"]}\ncontinue_on_failure = false\nnetwork = false\n\n[retention]\nmax_age_days = {r["max_age_days"]}\nmax_runs = {r["max_runs"]}\n'
    else:
        commands = detect_commands(repo)
        contract = "schema_version = 1\n\n[validation]\nrequired_commands = " + json.dumps(commands) + "\nshell = \"/bin/zsh\"\nper_command_timeout_seconds = 1200\ncontinue_on_failure = false\nnetwork = false\n\n[retention]\nmax_age_days = 30\nmax_runs = 50\n"
    template = asset(assets, "templates", "project.AGENTS.md").read_text()
    targets: dict[Path, str] = {contract_path: contract}
    agents = repo / "AGENTS.md"; targets[agents] = merge_marked(agents.read_text() if agents.exists() else "", managed_agents_text(template, commands))
    ignore = repo / ".gitignore"; old_ignore = ignore.read_text() if ignore.exists() else ""
    lines = old_ignore.splitlines()
    if ".codex/runtime/" not in lines: lines += ([""] if lines and lines[-1] else []) + [".codex/runtime/"]
    targets[ignore] = "\n".join(lines).rstrip() + "\n"
    task_path = repo / ".vscode/tasks.json"
    try: targets[task_path] = merge_tasks(task_path)
    except TwoStageError as exc:
        print(f"Conflict: {exc}", file=sys.stderr); print("Manual task fragment:\n" + json.dumps(task_object(), indent=2), file=sys.stderr); return EXIT_ENV
    print(f"Repository: {repo}\nDetected required commands:")
    for command in commands: print(f"  - {command}")
    for path, content in targets.items():
        old=path.read_text() if path.exists() else ""
        diff=difflib.unified_diff(old.splitlines(True),content.splitlines(True),fromfile=str(path),tofile=str(path)+" (planned)")
        print("".join(diff),end="")
    if args.dry_run: return 0
    if not args.yes:
        if not sys.stdin.isatty(): raise TwoStageError("Confirmation required; re-run with --yes", EXIT_ARGS)
        if input("\nApply these changes? Type yes: ").strip() != "yes": print("Cancelled"); return 0
    snapshots={path:(path.exists(),path.read_bytes() if path.exists() else b"",stat.S_IMODE(path.stat().st_mode) if path.exists() else None) for path in targets}
    written=[]
    try:
        fail_after=int(os.environ.get("TWO_STAGE_INIT_FAIL_AFTER","0"))
        for path, content in targets.items():
            atomic_text(path, content); written.append(path)
            if fail_after and len(written)>=fail_after: raise OSError("injected init write failure")
    except Exception as exc:
        for path in reversed(written):
            existed,raw,mode=snapshots[path]
            if existed:
                path.write_bytes(raw); os.chmod(path,mode)
            elif path.exists(): path.unlink()
        for parent in sorted({p.parent for p in written},key=lambda x:len(x.parts),reverse=True):
            try: parent.rmdir()
            except OSError: pass
        raise TwoStageError(f"Initialization rolled back after write failure: {exc}") from exc
    print("Project initialized.")
    return 0


def metadata_write(path: Path, data: dict) -> None: atomic_text(path, json.dumps(data, indent=2) + "\n")


def metadata_status(path: Path, status: str, **values) -> None:
    data = json.loads(path.read_text()); data.update(values); data["status"] = status
    if status in FINAL_STATUSES: data["finishedAt"] = now()
    metadata_write(path, data)


def event_summary(path: Path) -> dict:
    result = {"threadId": None, "tokenUsage": {}, "completedCavememSearches": 0, "eventCount": 0}
    terminal=False
    lines=path.read_text(encoding="utf-8",errors="strict").splitlines()
    for number,line in enumerate(lines,1):
        if terminal: raise TwoStageError(f"Unexpected JSONL event after turn.completed at line {number}",EXIT_REPORT)
        if not line.strip(): raise TwoStageError(f"Malformed blank JSONL event at line {number}",EXIT_REPORT)
        try: event=json.loads(line)
        except json.JSONDecodeError as exc: raise TwoStageError(f"Malformed JSONL event at line {number}: {exc}",EXIT_REPORT) from exc
        if not isinstance(event,dict) or not isinstance(event.get("type"),str): raise TwoStageError(f"Invalid JSONL event shape at line {number}",EXIT_REPORT)
        result["eventCount"]+=1; kind=event["type"]
        if kind=="thread.started":
            if result["threadId"] is not None or not isinstance(event.get("thread_id"),str): raise TwoStageError("Invalid or duplicate thread.started event",EXIT_REPORT)
            result["threadId"]=event["thread_id"]
        if kind in {"error","turn.failed"}: raise TwoStageError(f"Codex event stream reported {kind}",EXIT_REPORT)
        if kind=="turn.completed":
            if terminal or not isinstance(event.get("usage"),dict): raise TwoStageError("Invalid or duplicate turn.completed event",EXIT_REPORT)
            terminal=True; result["tokenUsage"]=event["usage"]
        item=event.get("item")
        if kind=="item.completed" and isinstance(item,dict) and item.get("type")=="mcp_tool_call" and item.get("server")=="cavemem" and item.get("tool")=="search" and item.get("status")=="completed" and item.get("error") is None:
            result["completedCavememSearches"]+=1
    if result["threadId"] is None or not terminal: raise TwoStageError("Incomplete Codex JSONL stream",EXIT_REPORT)
    return result


def invoke_codex(codex: str, target: Path, model: str, effort: str, sandbox: str,
                 prompt: Path, schema: Path, final: Path, events: Path, stderr_path: Path,
                 *, skip_git_check: bool = False, add_dirs: list[Path] | None = None) -> tuple[int, dict]:
    cmd = [codex, "exec", "--cd", str(target), "--model", model, "--sandbox", sandbox,
           "-c", f'model_reasoning_effort="{effort}"', "-c", 'approval_policy="never"',
           "-c", 'mcp_servers.cavemem.tools.search.approval_mode="approve"',
           "-c", 'mcp_servers.cavemem.tools.get_observations.approval_mode="approve"',
           "--json", "--output-schema", str(schema), "--output-last-message", str(final), "-"]
    if skip_git_check: cmd.insert(2, "--skip-git-repo-check")
    for path in add_dirs or []:
        cmd[2:2] = ["--add-dir", str(path)]
    with prompt.open() as inp, events.open("w") as out, stderr_path.open("w") as err:
        completed = subprocess.run(cmd, stdin=inp, stdout=out, stderr=err, text=True)
    # A non-empty event stream is still part of the contract when the process
    # exits non-zero: malformed, failed, or incomplete streams are report
    # failures and must never be downgraded to an ordinary stage failure.
    if events.stat().st_size:
        return completed.returncode, event_summary(events)
    return completed.returncode,{"threadId":None,"tokenUsage":{},"completedCavememSearches":0,"eventCount":0}


def tracked_state(repo: Path) -> dict[str,dict]:
    raw=subprocess.run(["git","ls-files","-s","-z"],cwd=repo,stdout=subprocess.PIPE,check=True).stdout
    result={}
    for entry in raw.split(b"\0"):
        if not entry: continue
        meta,path_raw=entry.split(b"\t",1); mode=meta.split()[0].decode(); path=path_raw.decode("utf-8","surrogateescape"); full=repo/path
        if full.is_symlink(): kind="symlink"; content=os.readlink(full).encode(); actual_mode="symlink"
        elif full.is_file(): kind="file"; content=full.read_bytes(); actual_mode=oct(stat.S_IMODE(full.stat().st_mode))
        else: kind="missing"; content=b""; actual_mode="missing"
        result[path]={"indexMode":mode,"actualMode":actual_mode,"kind":kind,"sha256":hashlib.sha256(content).hexdigest()}
    return result


def changed_tracked(before: dict, repo: Path) -> list[str]:
    after=tracked_state(repo)
    return sorted(path for path in set(before)|set(after) if before.get(path)!=after.get(path))


def validate_final(codex: str, target: Path, commands: list[str], timeout: int, shell: str, runtime: Path) -> list[dict]:
    validate_commands(commands); baseline = tracked_state(target); records=[]
    results = runtime / "validation"; results.mkdir(parents=True)
    for index, command in enumerate(commands, 1):
        started = time.monotonic(); stdout_path = results / f"{index:02d}.stdout.txt"; stderr_path = results / f"{index:02d}.stderr.txt"
        cmd = [codex, "sandbox", "-C", str(target), "-P", ":workspace", "--sandbox-state-disable-network", "--", shell, "-lc", command]
        timed_out = False
        with stdout_path.open("w") as out, stderr_path.open("w") as err:
            process=subprocess.Popen(cmd,stdout=out,stderr=err,text=True,start_new_session=True)
            try: returncode=process.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                timed_out=True; os.killpg(process.pid,signal.SIGTERM)
                try: process.wait(timeout=2)
                except subprocess.TimeoutExpired: os.killpg(process.pid,signal.SIGKILL); process.wait()
                returncode=None
        record = {"command": command, "exitCode": returncode, "timedOut": timed_out, "durationSeconds": round(time.monotonic()-started, 3),"stdout":str(stdout_path),"stderr":str(stderr_path)}; records.append(record)
        atomic_text(results / f"{index:02d}.json", json.dumps(record, indent=2)+"\n")
        changed = changed_tracked(baseline, target)
        if changed: raise TwoStageError("Validation modified tracked files: " + ", ".join(changed), EXIT_VALIDATION)
        if timed_out or returncode != 0:
            raise FailedValidationCommand(record)
    return records


def cleanup_retention(base: Path, age_days: int, max_runs: int) -> None:
    if not base.exists(): return
    completed = []
    cutoff = time.time() - age_days * 86400
    root=base.resolve()
    for path in base.iterdir():
        if path.is_symlink(): continue
        if not path.is_dir() or not re.fullmatch(r"\d{8}T\d{6}Z-[0-9a-f]{8}",path.name): continue
        if path.resolve().parent!=root: continue
        meta = path / "metadata.json"
        try: data = json.loads(meta.read_text())
        except Exception: continue
        if data.get("status") not in FINAL_STATUSES or data.get("keepRuntime"): continue
        completed.append((path.stat().st_mtime, path))
    completed.sort(reverse=True)
    for index, (mtime, path) in enumerate(completed):
        if mtime < cutoff or index >= max_runs: shutil.rmtree(path)


def lock_path(repo: Path) -> Path:
    raw=run_cmd(["git","rev-parse","--git-common-dir"],cwd=repo,stdout=subprocess.PIPE).stdout.strip()
    common=Path(raw); common=common if common.is_absolute() else (repo/common)
    return common.resolve()/"codex-two-stage.lock"


def acquire_lock(repo: Path, run_id: str) -> tuple[Path,str]:
    lock=lock_path(repo); token=uuid.uuid4().hex; source=str(repo.resolve())
    payload={"pid":os.getpid(),"startedAt":now(),"runId":run_id,"source":source,"token":token}
    for _ in range(2):
        try:
            fd=os.open(lock,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
            with os.fdopen(fd,"w") as handle: json.dump(payload,handle); handle.write("\n"); handle.flush(); os.fsync(handle.fileno())
            return lock,token
        except FileExistsError:
            try:
                current=json.loads(lock.read_text()); pid=current["pid"]
                valid=isinstance(pid,int) and pid>0 and isinstance(current.get("source"),str) and isinstance(current.get("token"),str)
                if not valid: raise ValueError("invalid lock")
                if current["source"]!=source: raise ValueError("lock source does not match canonical repository")
                os.kill(pid,0)
            except ProcessLookupError: lock.unlink(); continue
            except (OSError,ValueError,KeyError,json.JSONDecodeError) as exc: raise TwoStageError(f"Unsafe or unreadable repository lock: {lock}: {exc}",EXIT_LOCK) from exc
            raise TwoStageError(f"Repository run is already active (PID {pid}): {lock}",EXIT_LOCK)
    raise TwoStageError(f"Could not acquire repository lock: {lock}",EXIT_LOCK)


def release_lock(lock: Path, token: str, source: Path) -> None:
    try: data=json.loads(lock.read_text())
    except (OSError,json.JSONDecodeError): return
    if data.get("pid")==os.getpid() and data.get("token")==token and data.get("source")==str(source.resolve()): lock.unlink()


@contextmanager
def block_interrupt_signals():
    """Make lock acquisition ownership atomic with respect to SIGINT/SIGTERM."""
    watched={signal.SIGINT, signal.SIGTERM}
    if not hasattr(signal, "pthread_sigmask"):
        yield; return
    previous=signal.pthread_sigmask(signal.SIG_BLOCK, watched)
    try:
        yield
    finally:
        signal.pthread_sigmask(signal.SIG_SETMASK, previous)


def generate_patch(target: Path, patch: Path, initial_head: str, runtime: Path) -> None:
    index=runtime/"capture.index"; env=os.environ.copy(); env["GIT_INDEX_FILE"]=str(index)
    run_cmd(["git","read-tree",initial_head],cwd=target,env=env)
    run_cmd(["git","add","-A","--","."],cwd=target,env=env)
    result=run_cmd(["git","diff","--cached","--binary","--full-index",initial_head,"--"],cwd=target,stdout=subprocess.PIPE,env=env)
    if not result.stdout: raise TwoStageError("Worktree implementation produced no changes", EXIT_APPLY)
    atomic_text(patch, result.stdout)


def validate_workspace(codex: str, scope: WorkspaceScope, plan_commands: list[str], runtime: Path) -> list[dict]:
    """Run each contract in its owning repo; extras are explicitly workspace scoped."""
    before={p.source: tracked_state(p.source) for p in scope.projects}
    unselected=[repo for repo in discover_repositories(scope.root) if repo not in {p.source for p in scope.projects}]
    unselected_before={repo:tracked_state(repo) for repo in unselected}
    records=[]; seen=set()
    contract_commands=set()
    chains=[]
    for index, project in enumerate(scope.projects, 1):
        validation=project.contract["validation"]
        commands=validation["required_commands"]
        contract_commands.update(commands)
        chains.append((project, commands, runtime / f"project-{index:02d}"))
    # A repository's commands remain ordered; only isolated repositories run together.
    with ThreadPoolExecutor(max_workers=len(chains)) as executor:
        futures=[executor.submit(validate_final, codex, project.source, commands, project.contract["validation"]["per_command_timeout_seconds"], project.contract["validation"]["shell"], directory) for project,commands,directory in chains]
        failures=[]
        for future in futures:
            try: records.extend(future.result())
            except TwoStageError as error: failures.append(error)
    index=len(chains)
    for command in (plan_commands if not failures else []):
        if command in contract_commands or command in seen: continue
        seen.add(command); index += 1
        # The sandbox root remains a selected project.  The explicit cd retains
        # workspace-relative command semantics but cannot widen write access.
        scoped=f"cd {shlex.quote(str(scope.root))} && {command}"
        try:
            records.extend(validate_final(codex, scope.projects[0].source, [scoped], 1200, "/bin/zsh", runtime / f"workspace-{index:02d}"))
        except TwoStageError as error:
            failures.append(error)
            break
    for project in scope.projects:
        changed=changed_tracked(before[project.source], project.source)
        if changed: raise TwoStageError(f"Validation modified tracked files in {project.source}: " + ", ".join(changed), EXIT_VALIDATION)
    for repo in unselected:
        changed=changed_tracked(unselected_before[repo], repo)
        if changed: raise TwoStageError(f"Validation modified unselected repository: {repo}: " + ", ".join(changed), EXIT_VALIDATION)
    if failures:
        # A safety failure, timeout or unrelated execution failure stops any repair.
        raise next((error for error in failures if not repairable(error)), failures[0])
    return records


def repairable(error: TwoStageError) -> bool:
    return isinstance(error, FailedValidationCommand) and isinstance(error.record["exitCode"], int) \
        and 0 < error.record["exitCode"] < 126


def update_metrics(data: dict) -> None:
    usage = {}
    for entry in data.get("modelAttempts", []):
        for field, value in entry["tokenUsage"].items():
            if isinstance(value, int) and not isinstance(value, bool):
                usage[field] = usage.get(field, 0) + value
    attempts = data.get("validationAttempts", [])
    data["metrics"] = {
        "tokenUsage": usage,
        "finalCommandCount": sum(len(attempt["results"]) for attempt in attempts),
        "correctionCount": sum(entry["phase"] == "repair" for entry in data.get("modelAttempts", [])),
        "firstPassValidationPassed": attempts[0]["passed"] if attempts else None,
    }


def record_model_attempt(metadata: Path, role: str, phase: str, started: float,
                         returncode: int, summary: dict) -> None:
    data = json.loads(metadata.read_text())
    if phase != "repair":
        data[role].update(summary)
        stage = {"planner": "planning", "implementer": "implementing"}[role]
        data["stages"][stage].update({"finishedAt": now(), "exitCode": returncode})
    data.setdefault("modelAttempts", []).append({
        "role": role, "phase": phase, "exitCode": returncode,
        "durationSeconds": round(time.monotonic() - started, 3),
        "tokenUsage": summary["tokenUsage"],
    })
    update_metrics(data)
    metadata_write(metadata, data)


def implement_attempt(codex: str, target: Path, assets: Path, runtime: Path, metadata: Path,
                      task: str, inputs: dict[Path, bytes], *, failure: dict | None = None,
                      skip_git_check: bool = False, add_dirs: list[Path] | None = None) -> dict:
    prefix = "implementer" if failure is None else "implementer-repair"
    prompt = runtime / f"{prefix}-prompt.txt"
    report = runtime / f"{prefix}-report.json"
    plan = runtime / "plan.json"
    verify_inputs(inputs)
    atomic_text(prompt, stage_prompt(runtime, task, inputs[plan].decode("utf-8"), failure))
    started = time.monotonic()
    rc, summary = invoke_codex(
        codex, target, IMPLEMENTER_MODEL, IMPLEMENTER_EFFORT, "workspace-write",
        prompt, asset(assets, "schemas", "implementer-report.schema.json"), report,
        runtime / f"{prefix}-events.jsonl", runtime / f"{prefix}.stderr.txt",
        skip_git_check=skip_git_check, add_dirs=add_dirs,
    )
    record_model_attempt(metadata, "implementer", "initial" if failure is None else "repair", started, rc, summary)
    if rc:
        raise TwoStageError(f"Implementer failed with exit code {rc}", EXIT_IMPLEMENTER)
    verify_inputs(inputs)
    validator = asset(assets, "scripts", "validate_report.py")
    if subprocess.run([sys.executable, str(validator), str(report), "--plan", str(plan)]).returncode:
        raise TwoStageError("Invalid implementer report", EXIT_REPORT)
    return json.loads(report.read_text())


def validation_with_repair(validate, rerun_implementer, targets: list[Path], runtime: Path,
                           metadata: Path, manifest: dict, report: dict, inputs: dict[Path, bytes]) -> int:
    verify_context(manifest)
    metadata_status(metadata, "validating", implementerReport=report)
    data = json.loads(metadata.read_text())
    data["stages"]["validating"]["startedAt"] = now()
    metadata_write(metadata, data)
    for attempt in (1, 2):
        folder = runtime if attempt == 1 else runtime / "validation-attempt-2"
        baseline = {target: tracked_state(target) for target in targets}
        started = time.monotonic()
        failure = None
        try:
            records = validate(folder)
        except TwoStageError as error:
            failure = error
            directories = [folder / "validation", *folder.glob("project-*/validation"), *folder.glob("workspace-*/validation")]
            records = [
                json.loads(path.read_text())
                for directory in sorted(directories)
                for path in sorted(directory.glob("*.json"))
            ]
        data = json.loads(metadata.read_text())
        data["validationResults"] = records
        data.setdefault("validationAttempts", []).append({
            "attempt": attempt, "passed": failure is None, "results": records,
            "durationSeconds": round(time.monotonic() - started, 3),
        })
        update_metrics(data)
        metadata_write(metadata, data)
        verify_context(manifest)
        verify_inputs(inputs)
        if any(changed_tracked(before, target) for target, before in baseline.items()):
            raise TwoStageError("Validation modified tracked files", EXIT_VALIDATION)
        if failure is None:
            data["stages"]["validating"].update({"finishedAt": now(), "exitCode": 0})
            metadata_write(metadata, data)
            return 0
        if attempt != 1 or not repairable(failure):
            raise failure
        before_repair = {target: candidate_state(target, runtime) for target in targets}
        repaired = rerun_implementer(failure.record)
        verify_context(manifest)
        if repaired["status"] == "blocked":
            metadata_status(metadata, "blocked", implementerReport=repaired)
            return EXIT_IMPLEMENTER_BLOCKED
        data = json.loads(metadata.read_text())
        data["implementerReport"] = repaired
        metadata_write(metadata, data)
        if not any(candidate_state(target, runtime) != state for target, state in before_repair.items()):
            raise TwoStageError("Correction left the candidate unchanged", EXIT_VALIDATION)
    return EXIT_VALIDATION


def candidate_state(repo: Path, runtime: Path) -> dict:
    result = tracked_state(repo)
    untracked = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard", "-z"],
        cwd=repo, stdout=subprocess.PIPE, check=True,
    ).stdout
    for raw in untracked.split(b"\0"):
        if not raw:
            continue
        name = os.fsdecode(raw)
        path = repo / name
        if path.is_relative_to(runtime):
            continue
        if path.is_symlink():
            result[name] = ("symlink", os.readlink(path))
        elif path.is_file():
            result[name] = (stat.S_IMODE(path.stat().st_mode), hashlib.sha256(path.read_bytes()).hexdigest())
    return result


def cmd_run_workspace(args, assets: Path, scope: WorkspaceScope, task: str) -> int:
    if args.worktree: raise TwoStageError("--worktree supports exactly one selected repository", EXIT_ARGS)
    statuses = {}
    for project in scope.projects:
        status=run_cmd(["git", "status", "--porcelain"], cwd=project.source, stdout=subprocess.PIPE).stdout
        statuses[project.source] = status
        if status and not args.allow_dirty: raise TwoStageError(f"Worktree is dirty: {project.source}; use --allow-dirty to continue")
    required=list(dict.fromkeys(c for p in scope.projects for c in p.contract["validation"]["required_commands"]))
    validate_commands(required)
    run_id=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")+"-"+uuid.uuid4().hex[:8]
    home=Path(os.environ.get("CODEX_HOME",Path.home()/".codex")); base=home/"two-stage/workspace-runs"/hashlib.sha256(str(scope.root).encode()).hexdigest()[:16]
    runtime=base/run_id; metadata=None; locks=[]; interrupted=False; signal_exit=130
    def on_signal(signum, _frame):
        nonlocal interrupted,signal_exit; interrupted=True; signal_exit=130 if signum==signal.SIGINT else 143
        if metadata is not None and metadata.exists(): metadata_status(metadata,"interrupted",signal=signum,exitCode=signal_exit)
        for lock,token,source in reversed(locks): release_lock(lock,token,source)
        raise KeyboardInterrupt
    old_handlers={sig:signal.signal(sig,on_signal) for sig in (signal.SIGINT,signal.SIGTERM)}
    try:
        with block_interrupt_signals():
            for project in scope.projects: locks.append((*acquire_lock(project.source,run_id),project.source))
            runtime.mkdir(parents=True)
            manifest = write_context(runtime, task, scope, statuses, args)
            atomic_text(runtime / "task.txt", task)
            inputs = immutable_inputs(runtime, ("preflight.json", "workspace-context.json", "task.txt"))
            data={"schemaVersion":2,"startedAt":now(),"workspace":str(scope.root),"projects":[{"source":str(p.source),"contract":p.contract} for p in scope.projects],"repo":str(scope.projects[0].source),"source":str(scope.projects[0].source),"target":str(scope.root),"contract":scope.projects[0].contract,"instructionContext":manifest,"keepRuntime":args.keep_runtime,"worktree":{"enabled":False,"path":None,"branch":None},"planner":{"model":PLANNER_MODEL,"reasoning":PLANNER_EFFORT,"sandbox":"read-only"},"implementer":{"model":IMPLEMENTER_MODEL,"reasoning":IMPLEMENTER_EFFORT,"sandbox":"workspace-write"},"stages":{"planning":{"startedAt":now(),"finishedAt":None,"exitCode":None},"implementing":{"startedAt":None,"finishedAt":None,"exitCode":None},"validating":{"startedAt":None,"finishedAt":None,"exitCode":None}},"validationResults":[],"status":"planning"}
            metadata=runtime/"metadata.json"; metadata_write(metadata,data)
        plan_schema=asset(assets,"schemas","plan.schema.json")
        codex=os.environ.get("CODEX_BIN","codex")
        atomic_text(runtime/"planner-prompt.txt", stage_prompt(runtime, task))
        started = time.monotonic()
        rc,summary=invoke_codex(codex,scope.root,PLANNER_MODEL,PLANNER_EFFORT,"read-only",runtime/"planner-prompt.txt",plan_schema,runtime/"plan.json",runtime/"planner-events.jsonl",runtime/"planner.stderr.txt",skip_git_check=True)
        record_model_attempt(metadata, "planner", "initial", started, rc, summary)
        verify_inputs(inputs)
        verify_context(manifest)
        if rc: raise TwoStageError("Planner failed",EXIT_PLANNER)
        validator=asset(assets,"scripts","validate_plan.py")
        if subprocess.run([sys.executable,str(validator),str(runtime/"plan.json"),"--required-commands-json",json.dumps(required)]).returncode: raise TwoStageError("Planner output failed local validation",EXIT_SCHEMA)
        inputs.update(immutable_inputs(runtime, ("plan.json",)))
        plan = json.loads(inputs[runtime / "plan.json"])
        if plan["status"]=="blocked": metadata_status(metadata,"blocked",blockers=plan["blockers"]); return EXIT_BLOCKED
        if args.plan_only: metadata_status(metadata,"complete",planOnly=True); print(f"Plan ready: {runtime/'plan.json'}"); return 0
        verify_context(manifest); metadata_status(metadata,"implementing"); data=json.loads(metadata.read_text()); data["stages"]["implementing"]["startedAt"]=now(); metadata_write(metadata,data)
        implementer_target=scope.projects[0].source
        def run_implementer(failure=None):
            return implement_attempt(
                codex, implementer_target, assets, runtime, metadata, task, inputs, failure=failure,
                skip_git_check=True, add_dirs=[p.source for p in scope.projects[1:]],
            )
        report = run_implementer()
        if report["status"]=="blocked": metadata_status(metadata,"blocked",implementerReport=report); return EXIT_IMPLEMENTER_BLOCKED
        result = validation_with_repair(
            lambda folder: validate_workspace(codex, scope, plan["validationCommands"], folder),
            run_implementer, [p.source for p in scope.projects], runtime, metadata, manifest, report, inputs,
        )
        if result:
            return result
        metadata_status(metadata,"complete")
        print(f"Two-stage workspace workflow complete. Runtime: {runtime}")
        return 0
    except KeyboardInterrupt:
        return signal_exit
    except TwoStageError as exc:
        if metadata is not None and not interrupted:
            save_stage_failure(metadata, exc)
        print(f"{exc}. Runtime: {runtime}", file=sys.stderr)
        return exc.code
    finally:
        for sig,handler in old_handlers.items(): signal.signal(sig,handler)
        for lock,token,source in reversed(locks): release_lock(lock,token,source)


def cmd_run(args, assets: Path) -> int:
    if args.task_file is not None and args.task is not None: raise TwoStageError("Use either a task argument or --task-file, not both", EXIT_ARGS)
    task = args.task
    if args.task_file is not None: task = sys.stdin.read() if args.task_file == "-" else Path(args.task_file).read_text()
    if not task or not task.strip(): raise TwoStageError("Task must not be empty", EXIT_ARGS)
    scope=resolve_scope(args.workspace, args.repo)
    if len(scope.projects)>1: return cmd_run_workspace(args,assets,scope,task)
    source = scope.projects[0].source; contract = scope.projects[0].contract; required = contract["validation"]["required_commands"]
    status = run_cmd(["git", "status", "--porcelain"], cwd=source, stdout=subprocess.PIPE).stdout
    statuses = {source: status}
    if status and not args.worktree and not args.allow_dirty: raise TwoStageError("Worktree is dirty; use --allow-dirty to continue")
    if args.worktree and status: raise TwoStageError("--worktree requires a clean source repository")
    base = source / ".codex/runtime/two-stage"; cleanup_retention(base, contract["retention"]["max_age_days"], contract["retention"]["max_runs"])
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    runtime = base / run_id; metadata=None; source_head = run_cmd(["git", "rev-parse", "HEAD"], cwd=source, stdout=subprocess.PIPE).stdout.strip()
    target = source; worktree = None; branch = None; lock=None; lock_token=None
    interrupted = False; signal_exit=130
    def on_signal(signum, _frame):
        nonlocal interrupted,signal_exit; interrupted = True; signal_exit=130 if signum==signal.SIGINT else 143
        if metadata is not None and metadata.exists(): metadata_status(metadata, "interrupted", signal=signum,exitCode=signal_exit)
        if lock is not None and lock_token is not None: release_lock(lock,lock_token,source)
        raise KeyboardInterrupt
    old_handlers = {sig: signal.signal(sig, on_signal) for sig in (signal.SIGINT, signal.SIGTERM)}
    try:
        with block_interrupt_signals():
            lock,lock_token = acquire_lock(source,run_id)
            runtime.mkdir(parents=True)
            manifest = write_context(runtime, task, scope, statuses, args)
            metadata = runtime / "metadata.json"
            data = {"schemaVersion": 2, "startedAt": now(), "repo": str(source), "source": str(source), "sourceHead": source_head,
                    "planner": {"model": PLANNER_MODEL, "reasoning": PLANNER_EFFORT, "sandbox": "read-only"},"implementer": {"model": IMPLEMENTER_MODEL, "reasoning": IMPLEMENTER_EFFORT, "sandbox": "workspace-write"},
                    "target":str(source),"contract":contract,"workspace":str(scope.root),"projects":[{"source":str(source),"contract":contract}],"instructionContext":manifest,"keepRuntime":args.keep_runtime,"worktree":{"enabled":args.worktree,"path":None,"branch":None},"stages":{"planning":{"startedAt":now(),"finishedAt":None,"exitCode":None},"implementing":{"startedAt":None,"finishedAt":None,"exitCode":None},"validating":{"startedAt":None,"finishedAt":None,"exitCode":None}},"validationResults":[],"apply":{"state":"not_requested" if not args.worktree else "pending","checkedAt":None,"recheckedAt":None,"appliedAt":None,"transitions":[{"state":"not_requested" if not args.worktree else "pending","at":now()}]},"status":"planning"}
            metadata_write(metadata,data)
        if args.worktree:
            branch = f"codex/two-stage/{run_id}"; worktree_root=Path(os.environ.get("CODEX_HOME",Path.home()/".codex"))/"two-stage/worktrees"; worktree_root.mkdir(parents=True,exist_ok=True)
            worktree=worktree_root/run_id; run_cmd(["git", "worktree", "add", "-b", branch, str(worktree), source_head], cwd=source); target = worktree
            data = json.loads(metadata.read_text()); data["target"]=str(target); data["worktree"].update({"branch":branch,"path":str(worktree)}); metadata_write(metadata, data)
            manifest = write_context(runtime, task, scope, statuses, args, {source: target})
            data["instructionContext"] = manifest
            metadata_write(metadata, data)
        atomic_text(runtime / "task.txt", task)
        inputs = immutable_inputs(runtime, ("preflight.json", "workspace-context.json", "task.txt"))
        plan_schema = asset(assets, "schemas", "plan.schema.json")
        atomic_text(runtime / "planner-prompt.txt", stage_prompt(runtime, task))
        codex = os.environ.get("CODEX_BIN", "codex")
        started = time.monotonic()
        rc, summary = invoke_codex(codex, target, PLANNER_MODEL, PLANNER_EFFORT, "read-only", runtime/"planner-prompt.txt", plan_schema, runtime/"plan.json", runtime/"planner-events.jsonl", runtime/"planner.stderr.txt")
        record_model_attempt(metadata, "planner", "initial", started, rc, summary)
        verify_inputs(inputs)
        verify_context(manifest)
        if rc: raise TwoStageError(f"Planner failed with exit code {rc}", EXIT_PLANNER)
        if not (runtime/"plan.json").is_file() or not (runtime/"plan.json").stat().st_size: raise TwoStageError("Planner did not create a plan",EXIT_SCHEMA)
        validator = asset(assets, "scripts", "validate_plan.py")
        validated = subprocess.run([sys.executable, str(validator), str(runtime/"plan.json"), "--contract", str(source/".codex/two-stage.toml")])
        if validated.returncode: raise TwoStageError("Planner output failed local validation", EXIT_SCHEMA)
        inputs.update(immutable_inputs(runtime, ("plan.json",)))
        plan = json.loads(inputs[runtime / "plan.json"])
        if plan["status"] == "blocked": metadata_status(metadata, "blocked", blockers=plan["blockers"]); return EXIT_BLOCKED
        if args.plan_only: metadata_status(metadata, "complete", planOnly=True); print(f"Plan ready: {runtime/'plan.json'}"); return 0
        verify_context(manifest); metadata_status(metadata, "implementing"); data=json.loads(metadata.read_text()); data["stages"]["implementing"]["startedAt"]=now(); metadata_write(metadata,data)
        def run_implementer(failure=None):
            return implement_attempt(codex, target, assets, runtime, metadata, task, inputs, failure=failure)
        report = run_implementer()
        if report["status"] == "blocked": metadata_status(metadata, "blocked", implementerReport=report); return EXIT_IMPLEMENTER_BLOCKED
        result = validation_with_repair(
            lambda folder: validate_final(
                codex, target, plan["validationCommands"],
                contract["validation"]["per_command_timeout_seconds"], contract["validation"]["shell"], folder,
            ),
            run_implementer, [target], runtime, metadata, manifest, report, inputs,
        )
        if result:
            return result
        if args.worktree:
            patch = runtime / "changes.patch"; generate_patch(target, patch,source_head,runtime)
            data=json.loads(metadata.read_text()); data["apply"]["state"]="patch_created"; data["apply"]["transitions"].append({"state":"patch_created","at":now()}); metadata_write(metadata,data)
            if run_cmd(["git", "rev-parse", "HEAD"], cwd=source, stdout=subprocess.PIPE).stdout.strip() != source_head or run_cmd(["git", "status", "--porcelain"], cwd=source, stdout=subprocess.PIPE).stdout: raise TwoStageError(f"Source changed; patch and worktree preserved: {patch}", EXIT_APPLY)
            checked = subprocess.run(["git", "apply", "--check", str(patch)], cwd=source)
            if checked.returncode: raise TwoStageError(f"Patch cannot be applied; worktree preserved: {worktree}", EXIT_APPLY)
            data=json.loads(metadata.read_text()); data["apply"].update({"state":"checked","checkedAt":now()}); data["apply"]["transitions"].append({"state":"checked","at":data["apply"]["checkedAt"]}); metadata_write(metadata,data)
            if run_cmd(["git", "rev-parse", "HEAD"], cwd=source, stdout=subprocess.PIPE).stdout.strip()!=source_head or run_cmd(["git","status","--porcelain"],cwd=source,stdout=subprocess.PIPE).stdout: raise TwoStageError(f"Source changed after apply check; artifacts preserved: {patch}",EXIT_APPLY)
            data=json.loads(metadata.read_text()); data["apply"].update({"state":"rechecked","recheckedAt":now()}); data["apply"]["transitions"].append({"state":"rechecked","at":data["apply"]["recheckedAt"]}); metadata_write(metadata,data)
            run_cmd(["git", "apply", str(patch)], cwd=source)
            data=json.loads(metadata.read_text()); data["apply"].update({"state":"applied","appliedAt":now()}); data["apply"]["transitions"].append({"state":"applied","at":data["apply"]["appliedAt"]}); metadata_write(metadata,data)
            run_cmd(["git", "worktree", "remove", "--force", str(worktree)], cwd=source); run_cmd(["git", "branch", "-D", branch], cwd=source); worktree = None
        metadata_status(metadata, "complete"); print(f"Two-stage workflow complete. Runtime: {runtime}"); return 0
    except KeyboardInterrupt:
        return signal_exit
    except TwoStageError as exc:
        if metadata is None:
            print(str(exc), file=sys.stderr); return exc.code
        if not interrupted:
            save_stage_failure(metadata, exc)
        print(f"{exc}. Runtime preserved: {runtime}", file=sys.stderr); return exc.code
    finally:
        for sig, handler in old_handlers.items(): signal.signal(sig, handler)
        if lock is not None and lock_token is not None: release_lock(lock,lock_token,source)


def save_stage_failure(metadata: Path, error: TwoStageError) -> None:
    data = json.loads(metadata.read_text())
    stage = data.get("status")
    if stage in data["stages"] and data["stages"][stage].get("finishedAt") is None:
        data["stages"][stage].update({"finishedAt": now(), "exitCode": error.code})
    metadata_write(metadata, data)
    metadata_status(metadata, "failed", error=str(error), exitCode=error.code)


def instruction_chain(repo: Path, cwd: Path, fallbacks: list[str]) -> list[str]:
    repo, cwd = repo.resolve(), cwd.resolve()
    chain = []
    home = Path(os.environ.get("CODEX_HOME", Path.home()/".codex"))
    candidates=[home/"AGENTS.override.md",home/"AGENTS.md"]
    chosen=next((p for p in candidates if p.is_file() and p.read_text().strip()),None)
    if chosen: chain.append(str(chosen))
    relative=cwd.relative_to(repo); directories=[repo]
    current=repo
    for part in relative.parts: current=current/part; directories.append(current)
    for base in directories:
        candidates=[base/"AGENTS.override.md",base/"AGENTS.md",*(base/name for name in fallbacks)]
        chosen=next((p for p in candidates if p.is_file() and p.read_text().strip()),None)
        if chosen: chain.append(str(chosen))
    return chain


def cmd_doctor(args, assets: Path) -> int:
    failures = []; scope=resolve_scope(args.workspace, args.repo); repo=scope.projects[0].source
    requested=Path(args.repo[0]).resolve() if args.repo and len(args.repo)==1 and under(Path(args.repo[0]),repo) else repo
    codex = os.environ.get("CODEX_BIN", "codex"); cavemem = os.environ.get("CAVEMEM_BIN", "cavemem")
    for name, command in (("Git", ["git","--version"]),("Python",[sys.executable,"--version"]),("Codex", [codex, "--version"]), ("Cavemem", [cavemem, "--version"])):
        result = subprocess.run(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE); print(f"{name}: {result.stdout.strip() or result.stderr.strip()}"); failures += ([] if result.returncode == 0 else [name])
    try: contract = read_contract(repo); print("Contract: valid")
    except TwoStageError as exc: print(f"Contract: FAIL: {exc}"); failures.append("contract"); contract = None
    home = Path(os.environ.get("CODEX_HOME", Path.home()/".codex")); manifest = home/"two-stage-install-manifest.json"; config_data={}
    try:
        config_data=tomllib.loads((home/"config.toml").read_text()); agents=config_data["agents"]
        assert agents["enabled"] is True and agents["max_concurrent_threads_per_session"]==2 and agents["interrupt_message"] is True
        print("Global agents config: valid")
    except Exception as exc: print(f"Global agents config: FAIL: {exc}"); failures.append("global agents config")
    try:
        data = json.loads(manifest.read_text()); mismatches=[]
        for item in data["managedFiles"]:
            path=Path(item["path"]); actual=hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "missing"
            if actual != item["sha256"]: mismatches.append(str(path))
        required={"schemaVersion","installedAt","codexHome","backupDirectory","lastBackupDirectory","managedFiles","managedAgentsBlock","agentsKeysPreviouslyPresent","wrapperPath","plannerModel","plannerReasoning","implementerModel","implementerReasoning"}
        if set(data)!=required or data.get("schemaVersion") != 2 or data.get("codexHome")!=str(home) or mismatches: raise ValueError("schema/content/hash mismatch: "+", ".join(mismatches))
        print("Manifest: valid hashes")
    except Exception as exc: print(f"Manifest: FAIL: {exc}"); failures.append("manifest")
    try:
        mcp = subprocess.run([codex, "mcp", "list"], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if mcp.returncode or "cavemem" not in mcp.stdout.lower(): print("MCP: Cavemem unavailable (diagnostic only)")
        else: print("MCP: Cavemem visible")
    except FileNotFoundError:
        print("MCP: Codex unavailable (diagnostic only)")
    try:
        status = subprocess.run([cavemem, "status"], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if status.returncode or not re.search(r"ides:.*codex", status.stdout, re.I): print("Cavemem: unavailable (diagnostic only)")
        else: print("Cavemem: Codex wiring confirmed")
    except FileNotFoundError:
        print("Cavemem: unavailable (diagnostic only)")
    for path, model, effort, sandbox in ((home/"agents/planner.toml", PLANNER_MODEL, PLANNER_EFFORT, "read-only"), (home/"agents/implementer.toml", IMPLEMENTER_MODEL, IMPLEMENTER_EFFORT, "workspace-write")):
        try:
            agent=tomllib.loads(path.read_text()); assert agent["model"]==model and agent["model_reasoning_effort"]==effort and agent["sandbox_mode"]==sandbox and "mcp_servers" not in agent
            print(f"Agent {path.stem}: valid")
        except Exception as exc: print(f"Agent {path.stem}: FAIL: {exc}"); failures.append(path.stem)
    probe = subprocess.run([codex, "sandbox", "-C", str(repo), "-P", ":workspace", "--sandbox-state-disable-network", "--", contract["validation"]["shell"] if contract else "/bin/zsh", "-lc", "true"])
    if probe.returncode: failures.append("sandbox"); print("Sandbox: FAIL")
    else: print("Sandbox: workspace/no-network profile works")
    fallbacks=config_data.get("project_doc_fallback_filenames",[]) if isinstance(config_data.get("project_doc_fallback_filenames",[]),list) else []
    chain=instruction_chain(repo,requested,fallbacks); print("AGENTS.md chain:"); [print(f"  {x}") for x in chain]
    print(f"Workspace: {scope.root}")
    print("Selected repositories:"); [print(f"  {p.source}") for p in scope.projects]
    print(".ai precedence (workspace then repository-local):")
    for item in context_manifest(scope)["aiFiles"]: print(f"  [{item['scope']}] {item['path']}")
    if args.deep and not failures:
        print("Deep smoke: two independent read-only structured model calls")
        with tempfile.TemporaryDirectory(prefix="two-stage-doctor-") as raw:
            temp=Path(raw)
            calls=[("planner",PLANNER_MODEL,PLANNER_EFFORT,asset(assets,"schemas","plan.schema.json"),"Return a blocked plan with one blocker and no repository changes."),("implementer",IMPLEMENTER_MODEL,IMPLEMENTER_EFFORT,asset(assets,"schemas","implementer-report.schema.json"),"Return a blocked report with one blocker and no repository changes.")]
            for name,model,effort,schema,prompt_text in calls:
                prompt=temp/f"{name}.prompt"; atomic_text(prompt,prompt_text+"\n")
                try: rc,summary=invoke_codex(codex,repo,model,effort,"read-only",prompt,schema,temp/f"{name}.json",temp/f"{name}.jsonl",temp/f"{name}.stderr")
                except TwoStageError as exc: print(f"Deep {name}: FAIL: {exc}"); failures.append(f"deep {name}"); continue
                if rc: failures.append(f"deep {name}")
    if failures: print("Doctor failed: "+", ".join(failures), file=sys.stderr); return EXIT_ENV
    print("doctor: ok"); return 0


def main() -> int:
    parser=argparse.ArgumentParser(prog="codex-two-stage"); sub=parser.add_subparsers(dest="command")
    init=sub.add_parser("init"); init.add_argument("--repo", default="."); init.add_argument("--dry-run", action="store_true"); init.add_argument("--yes", action="store_true")
    run=sub.add_parser("run"); run.add_argument("task", nargs="?"); run.add_argument("--workspace"); run.add_argument("--repo", action="append"); run.add_argument("--task-file"); run.add_argument("--worktree", action="store_true"); run.add_argument("--keep-runtime", action="store_true"); run.add_argument("--allow-dirty", action="store_true"); run.add_argument("--plan-only", action="store_true")
    run.add_argument("--package", help="Package directory relative to the selected workspace")
    run.add_argument("--constraint", action="append", default=[], help="Additional constraint carried to both stages")
    doctor=sub.add_parser("doctor"); doctor.add_argument("--workspace"); doctor.add_argument("--repo", action="append"); doctor.add_argument("--deep", action="store_true")
    argv=sys.argv[1:]
    if argv and argv[0] not in {"init","run","doctor","-h","--help"}: argv=["run"]+argv
    args=parser.parse_args(argv)
    script=Path(__file__).resolve(); assets=script.parent.parent if script.parent.name == "scripts" else script.parent
    try:
        if args.command=="init": return cmd_init(args, assets)
        if args.command=="run": return cmd_run(args, assets)
        if args.command=="doctor": return cmd_doctor(args, assets)
        parser.print_help(); return EXIT_ARGS
    except TwoStageError as exc: print(exc, file=sys.stderr); return exc.code


if __name__ == "__main__": raise SystemExit(main())
