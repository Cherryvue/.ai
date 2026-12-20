"""Validate the installable instruction package without loading every skill."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKILLS = frozenset({
    "plan-task", "execute-plan", "implement-feature", "diagnose-defect",
    "fix-defect", "code-review", "simplicity-review", "write-unit-tests",
    "write-integration-tests", "review-tests", "nf-module-generation",
    "design-system-module-generation", "add-subpage-tabled", "framework-upgrade",
    "validate-deterministic-persistence", "validate-transactional-consistency",
    "validate-module-boundaries", "validate-specification-compliance",
    "implement-architecture-rule",
})
COMMON = ("agent.md", "project.md", "framework_contracts.md", "final_simplicity_review.md")
MAX_LINES = 230
MAX_PROFILE_LINES = 1900
MAX_PROFILE_WORDS = 8000
SKILL_FILENAME = "SKILL.md"
REFERENCE = re.compile(r"`([\w./-]+\.md)`")


def inside(path: Path, root: Path) -> bool:
    return path.resolve().is_relative_to(root.resolve())


def profile_paths(root: Path, skill: str) -> tuple[Path, ...]:
    """Return only files selected by one task profile."""
    scope = list(COMMON)
    if skill == "add-subpage-tabled":
        scope.append("frontend_arch.md")
    if skill in {"write-unit-tests", "write-integration-tests", "review-tests", "validate-deterministic-persistence", "validate-transactional-consistency", "validate-specification-compliance", "implement-architecture-rule"}:
        scope.append("testing.md")
    if skill in {"validate-deterministic-persistence", "validate-transactional-consistency", "validate-module-boundaries", "validate-specification-compliance", "implement-architecture-rule"}:
        scope.append("backend_arch.md")
        scope.append("review.md")
    return tuple(root / name for name in scope) + (root / "skills" / skill / SKILL_FILENAME,)


def validate_skills(root: Path, skill_dir: Path, found: set[str]) -> list[str]:
    errors: list[str] = []
    for skill in sorted(SKILLS & found):
        path = skill_dir / skill / SKILL_FILENAME
        if not inside(path, root) or not path.is_file():
            errors.append(f"Skill escapes package or is missing: {path}")
            continue
        content = path.read_text(encoding="utf8")
        if not content.startswith(f"---\nname: {skill}\ndescription: ") or "\n---\n" not in content:
            errors.append(f"Invalid skill metadata: {path}")
        for ref in REFERENCE.findall(content):
            target = root / ref
            if not inside(target, root) or not target.is_file():
                errors.append(f"Missing or external reference: {path}: {ref}")

    return errors


def validate_indexes(root: Path) -> list[str]:
    errors: list[str] = []
    for name in ("testing.md", "backend_arch.md"):
        path = root / name
        if not path.is_file() or not inside(path, root):
            errors.append(f"Missing instruction index: {path}")
            continue
        for ref in REFERENCE.findall(path.read_text(encoding="utf8")):
            if not ref.startswith("standards/"):
                continue
            target = root / ref
            if not inside(target, root) or not target.is_file():
                errors.append(f"Missing or external reference: {ref}")

    return errors


def validate_file_sizes(root: Path) -> list[str]:
    errors: list[str] = []
    files = (root / "agent.md", root / "project.md", *(root / "skills" / name / SKILL_FILENAME for name in SKILLS))
    for path in files:
        if path.is_file() and len(path.read_text(encoding="utf8").splitlines()) > MAX_LINES:
            errors.append(f"Instruction file exceeds {MAX_LINES} lines: {path}")

    return errors


def validate_profiles(root: Path) -> list[str]:
    errors: list[str] = []
    for skill in SKILLS:
        paths = profile_paths(root, skill)
        if not all(path.is_file() and inside(path, root) for path in paths):
            errors.append(f"Incomplete selected profile: {skill}")
            continue
        selected = [path.read_text(encoding="utf8") for path in paths]
        lines = sum(sum(bool(line.strip()) for line in content.splitlines()) for content in selected)
        words = sum(len(content.split()) for content in selected)
        if lines > MAX_PROFILE_LINES or words > MAX_PROFILE_WORDS:
            errors.append(f"Selected profile exceeds budget: {skill} ({lines} lines, {words} words)")
    return errors


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    root = root.resolve()
    skill_dir = root / "skills"
    found = {path.name for path in skill_dir.iterdir() if path.is_dir() or path.is_symlink()}
    if found != SKILLS:
        errors.append(f"Skill catalog mismatch: missing={sorted(SKILLS - found)}, extra={sorted(found - SKILLS)}")

    errors.extend(validate_skills(root, skill_dir, found))
    errors.extend(validate_indexes(root))
    errors.extend(validate_file_sizes(root))
    errors.extend(validate_profiles(root))
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        raise SystemExit("\n".join(problems))
    print("Instruction metadata, references, and selected profiles OK")
