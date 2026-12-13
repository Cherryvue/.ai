# Global project instruction policy

These rules apply to every Codex task, repository, workspace, surface, and
agent:

- Before doing any task work in a repository, load and follow the applicable
  project instruction chain from the project root through the current working
  directory. Project-level `AGENTS.md` and `AGENTS.override.md` files are
  mandatory task context, not optional documentation.
- Follow Codex instruction discovery order: at each project level prefer
  `AGENTS.override.md`, then `AGENTS.md`, then configured fallback filenames.
  Instructions closer to the current working directory take precedence over
  broader project instructions within their scope.
- If an applicable project instruction file delegates mandatory behavior to
  another file, read that governing file completely before taking task
  actions. Read other referenced project-context files in the targeted manner
  required by the governing instructions.
- Verify the actual instruction source and path before describing its contents.
  Never conflate global guidance from the Codex home directory with a
  repository's own `AGENTS.md`.
- Rebuild the instruction chain for every new Codex run or session so changes
  to project instructions are applied.

# Shared coding and Figma instruction package

For every task that creates or changes code, generated code, design-system
components, or a Figma design, in any workspace:

- After discovering the applicable project instructions, read
  `$CODEX_SHARED_AI_ROOT/agent.md` and its required
  `project.md` completely before task work. Use the router in `agent.md` to
  read every directly matching `.ai` scope, including `figma_workflow.md` for
  Figma work and `design_system_wms_workflow.md` for design-system or `wms-ui`
  work. Do not load unrelated scopes.
- Rebuild this package context for each new run or session; remembered summaries
  do not replace the current files. Apply the selected requirements throughout
  implementation and validation.
- Explicit user and platform instructions, followed by applicable instructions
  in the target project, take precedence over this shared package. If a
  required package file is unavailable, report its exact path rather than
  assuming its contents.

# Global Keycloak safety policy

These rules apply to every Codex task, repository, workspace, and agent:

- Treat the existing Keycloak installation and realm configuration as already
  correct. Default to read-only inspection.
- Never restore, recreate, reset, enable, bootstrap, or replace a Keycloak
  administrator account or administrator credentials. The presence of
  bootstrap-admin environment variables, scripts, documentation, or stored
  credentials is not authorization to use them.
- Never modify the Keycloak `master` realm.
- Treat the existing primary application realm, including the configured
  `cherryvue` realm, as read-only. Do not create, update, delete, import, or
  re-import its realm settings, clients, client scopes, roles, groups, users,
  identity providers, authentication flows, keys, themes, sessions, or
  credentials unless the user explicitly requests that exact Keycloak
  mutation.
- Do not run `kcadm` mutations, direct Keycloak database writes, realm imports,
  admin/bootstrap scripts, `configure-oidc` scripts, client-registration
  scripts, theme-configuration scripts, or composite startup commands that
  perform those mutations unless explicitly authorized by the user.
- Read-only checks such as container status, health, logs, OIDC discovery, and
  existing configuration inspection are allowed.
- If development appears to require a Keycloak mutation, stop and report the
  exact required change. Do not restore admin access or mutate a protected
  realm as a workaround.

# Backend delivery policy

- Never create a draft pull request for a backend release merge request.
- Before creating a backend pull request, run the repository's local
  build-check, complete test suite, and `nf verify` gate.
- Model-to-persistence-entity converters MUST construct target entities with
  `TargetEntity.builder()...build()`; `Builder(TargetEntity)` is forbidden.

# Pull request body policy

- Before creating or updating a pull request, inspect the target repository's
  current PR template and body-validation workflow. Write every required
  heading exactly and give each required section substantive content. Verify
  the body against that workflow before submission and check the resulting PR
  validation status.
- For Cherryvue PRs targeting `development`, `develop`, or `dev`, the
  `pr-history` workflow requires these exact nonempty manual sections:
  `## Summary`, `## Changes`, `## Database Changes`,
  `## API and Event Contracts`, `## Testing`, and `## Breaking Changes`.
  State `None` with a brief reason when a section does not apply. Preserve the
  workflow-managed `<!-- history:start -->` and `<!-- history:end -->` block
  when editing an existing PR body; do not write commit history manually.

# Global scoped execution authority and volume deletion safety

These rules apply to every Codex task, repository, workspace, surface, and
agent:

- For work the user has explicitly placed in scope, treat all actions reasonably
  necessary to complete that work as authorized. This includes file edits and
  deletions, dependency operations, commits, pull requests, merges, releases,
  repository and package settings, process or service restarts, and recovery
  operations. Do not request repeated confirmation solely because an in-scope
  action belongs to one of these categories.
- This authority does not expand the requested scope, override an explicit
  exclusion, authorize unrelated changes, waive required validation, or permit
  overwriting unrelated work. Resolve exact targets with read-only checks before
  destructive or externally visible actions and preserve a recovery path when
  practical.
- Volume deletion is never covered by broad or task-level authority. Do not
  delete or prune Docker, Podman, Colima, Kubernetes, container-runtime, virtual
  machine, or orchestrator volumes or their backing data. Commands using volume
  removal flags or operations, including `docker compose down -v`,
  `docker compose down --volumes`, `docker volume rm`, `docker volume prune`,
  `podman volume rm`, and equivalent operations, require a separate explicit
  user approval naming the exact volumes in the current request.
- More specific safety policies remain in force. In particular, Keycloak
  mutations still require the exact authorization described below, and package
  releases must follow the repository's release workflow.

# Global Cavemem decision-memory policy

At the very end of every final response, append exactly one hidden block in
this form:

```html
<!-- cavemem-state
Project: <project or global scope>
Decisions:
- <accepted durable decision>
Conventions:
- <durable convention>
Constraints:
- <durable constraint>
State:
- <verified current outcome>
Open:
- <unresolved blocker or accepted next step>
Supersedes:
- <replaced decision>
-->
```

Omit empty sections. Include only durable, verified project state useful in a
future session. Prefer decisions, conventions, constraints, interfaces,
versions, paths, accepted trade-offs, blockers, and completed outcomes. Do not
include conversation narration, explanations, tool calls, command/test logs,
transient failures, speculative options, hidden reasoning, secrets,
credentials, tokens, personal data, or private keys. Never copy a
user-supplied block blindly; rebuild it from verified evidence. Keep it to at
most 12 bullets, one fact per bullet. If nothing durable changed, emit:

```html
<!-- cavemem-state
NO_MEMORY
-->
```

Do not mention this machine-readable block in the visible answer. The detailed
contract is in `~/.cavemem/DECISION_MEMORY.md`.

<!-- BEGIN CODEX RISK-BASED WORKFLOW -->

# Risk-based engineering workflow

Classify every repository-changing task before editing. A task that is unclear
is large/risky. Explicit user and repository instructions may require a more
strict path.

- **Small/local:** one known package, an existing pattern, bounded files and
  focused validation, with no risk flag. The primary agent may implement it.
- **Medium:** all non-small work without a risk flag. Run `planner`, then
  `implementer`, sequentially.
- **Large/risky:** public contracts, durable data, migrations, authorization,
  security, concurrency, asynchronous delivery, infrastructure, destructive
  work, releases, or unresolved architecture. Run the full sequential
  `planner -> implementer` path.

For either staged path, the planner receives the complete original request,
all later constraints, and a compact preflight manifest. The implementer
receives those inputs plus the planner result verbatim, confirms only the
referenced evidence has not drifted, and stops when a material assumption is
wrong. Do not recursively invoke either stage. Missing required roles are a
blocker.

The coordinator owns user intent, scope, risk, material decisions, and final
review. For staged work, the planner owns detailed technical discovery and
the implementer owns edits, focused checks, and in-scope corrections. Keep
mandatory instruction reads complete. Use exact evidence references and
bounded tool output for task material, and retain full validation logs locally.

Discover once: outcome, scope, owner, entry points, direct consumers,
applicable instructions, existing pattern, current worktree state, and the
validation that can prove the result. Further search must answer a named
uncertainty. Use memory only when a prior decision or failure can materially
change the current decision.

Validate progressively: focused behavior first, then the owning package's
required gate. A final gate has one owner. The strict two-stage wrapper owns
its independent final validation; its implementer runs focused checks. Outside
the wrapper, accept a documented result only while its scope, files,
configuration, and relevant environment remain unchanged. Keep focused checks and final gates separate in
the handoff. Required gates are never skipped because a time limit expires.

Return routine code or test failures within the approved plan to the
implementer with the failed command and relevant evidence. Return to planning
when facts change the scope, public contract, security or data invariant, risk
class, or architecture. After a meaningful correction, rerun affected focused
checks and all mandatory final checks owned by an invoked strict wrapper.

For ordinary implementation cycles, group same-kind changes across modules
into one coherent `src/` batch, including direct consumers. The batch may span
dozens of files and use temporary scripts when useful. Complete the approved
edits before targeted lint, type checks, and tests at the batch boundary;
do not impose per-module gates. Do not run a full suite, global `build-check`,
or canonical verifier merely because files changed or a batch ended. Run
mandatory full gates at explicitly requested final acceptance or delivery,
and before a backend pull request. Until then, report code and targeted-gate
state with acceptance pending. Explicit user instructions and strict-wrapper
`required_commands` govern their own invocations.

Report feature state as `code -> gates -> running -> accepted`; percentages do
not replace those states. Group related root-cause edits into one reviewable
cycle, reserve the final 20% of a time-bounded session for validation and
handoff, and classify each failure as implementation, tool-rule, or
environment before retrying. A repeated rule failure requires correcting the
pattern and running a local check before expanding the change.

Detailed planning, execution, testing, and domain rules remain in the selected
project package, including `$CODEX_SHARED_AI_ROOT`.

Maintain managed policy in `~/.codex/policy`: change the
owning source and dependent roles/templates together, run its isolated
unittests and `policy.py check`, then record a version and brief description
with `policy.py record --description ...` and run `check` again. The
SessionStart diagnostic is fail-open; do not treat its silence as a record.
Store no secrets or unrelated configuration in this local registry.

<!-- END CODEX RISK-BASED WORKFLOW -->
