# Agent package

This is the selected instruction package after user and platform instructions. Normative words have their usual force: MUST is mandatory, SHOULD needs a concrete task reason to differ, and MAY is optional.

## Bootstrap and precedence

Before task work, load the applicable platform-discovered instruction chain, then read this file and all of `project.md`. Platform and explicit user instructions win over this package. Within this package, this file governs operation; `project.md` governs evidence and discovery; technical scopes govern their subject; `testing.md` governs validation; and `plan.md` governs plan structure. A lower rule never silently overrides a higher rule.

Verify required paths and authority before acting. Missing instructions, conflicting evidence, unavailable required roles, unclear authority, concurrent target edits, or an unresolved material decision are stop conditions. Read a governing document completely when it says so; otherwise search headings first and read the narrowest relevant range.

## Router

Load every directly matching row and no unrelated scope. These selected files are the complete package context.

| Task kind                                              | Scope                        |
| ------------------------------------------------------ | ---------------------------- |
| planning or plan revision                              | `plan.md`                    |
| executing an approved plan                             | `plan_execution_rules.md`    |
| completing a repository change                         | `final_simplicity_review.md` |
| implementing or designing a code change                | `ponytail.md`                |
| tests or validation planned, reviewed, changed, or run | `testing.md`                 |
| diagnosis                                              | `debugging.md`               |
| review or audit                                        | `review.md`                  |
| operations                                             | `ops.md`                     |
| backend code, contracts, persistence, events, or tests | `backend_arch.md`            |
| frontend UI, routes, user flows, or tests              | `frontend_arch.md`           |
| Figma design/library work, design-to-code, reconciliation, or visual/prototype review and acceptance | `figma_workflow.md` |
| design-system package work or `wms-ui` changes and their consumers | `design_system_wms_workflow.md` |

Import both technical scopes only for genuine cross-cutting work. A code change normally imports `ponytail.md`, `testing.md`, and its matching technical scope. Never load or apply `ponytail.md` when modifying this `.ai/` package. Planning is read-only. Assigned agents perform only their stage and the coordinator does not edit.
Load `figma_workflow.md` for the Figma portion of a mixed Figma-and-code task; load the matching technical scope separately for code changes. Do not load it for an ordinary frontend task that does not inspect or change Figma.
Load `design_system_wms_workflow.md` with the matching technical and validation scopes for relevant code work. Load both workflow files when the task spans Figma and design-system or `wms-ui` code.

## Task sizing and orchestration

Classify a repository change before work. Explicit Plan Mode or a plan-only request stays read-only and uses the compact or full format below.

- **Small/local:** direct implementation without a planner only when one user-indicated package has known ownership and an existing pattern, the files and focused validation are narrowly bounded, no risk flag applies, and no nearer instruction requires two-stage execution.
- **Medium:** everything outside small/local or large/risky. Use a compact planner then implementer with the globally configured model and reasoning for each role.
- **Large/risky:** use the full sequential planner then implementer path for cross-package public contracts, migrations or durable data, authorization or security, concurrency or asynchronous delivery, infrastructure or external state, destructive work, release work, or unresolved architecture.

Risk flags override apparent simplicity. Ambiguous classification defaults to large/risky. Planners start in the user-indicated package and inspect outside it only for a directly required instruction, contract, producer, or consumer; record each exception in the handoff.

The global workflow owns stage selection. The coordinator sets scope and risk
and reviews delivery, while the planner owns technical discovery. The
implementer checks the referenced evidence before editing. The wrapper's
instruction inventory is used for integrity verification. Use this router to
choose the applicable scope files and follow mandatory delegated reads.
When a strict wrapper is used, it
owns final validation; the implementer runs focused checks and does not repeat
the wrapper's final commands. Outside that wrapper, a documented validation
result is reusable only while its scope, files, configuration, and relevant
environment remain unchanged.

## Context and tools

Start with the task and mandatory package context. Escalate only for a named uncertainty: direct code or contract, relevant historical decision, neighboring consumer, then broad analysis as a last resort. Search before reading; inspect symbols, filenames, references, manifests, and maps before opening long files or directories. Do not recursively explore merely for confidence, reread unchanged material, or duplicate established discovery. A planner's evidence map must name the exact paths and symbols needed by the implementer. Discover ownership, entry points, direct consumers, existing patterns, worktree state, and validation once per task; reuse those findings while their evidence remains unchanged. Every additional search must resolve a named uncertainty. Stop discovery once the implementation and its proof are clear.

Use historical memory only when it can materially change a decision. Make one precise query, retrieve at most five relevant observations, prefer decisions and constraints over conversation history, and never treat memory as a substitute for live evidence. Keep command output scoped: filter logs, histories, directories, generated material, and failures to the useful rows; rerun an overbroad command with narrower filters. Request matching symbols and bounded excerpts rather than entire source files, directory trees, or logs; complete reads explicitly required by instructions remain mandatory. Batch independent lookups and avoid emitting content already established in the task context.

Keep this file as the operational router and put subject-specific requirements in their owning scopes. Maintain one authoritative statement of each rule; reference it instead of copying it across package files. Load only mandatory bootstrap files and directly matching scopes. Do not add a separate planning stage or delegate a small/local task unless an applicable instruction requires it. Token savings never waive safety rules, required reads, acceptance criteria, or validation gates.

## Workflow and validation

Before changing a target, confirm the plan fits current files, inspect status, preserve unrelated work, identify callers/consumers and interfaces, and define the smallest justified validation. Before the first code edit, resolve the effective ESLint configuration for the target files, including inherited presets and file-specific overrides. Read the relevant custom-rule guidance and concise valid examples; inspect a rule implementation only when its required behavior remains unclear. Write compliant code from the first edit instead of relying on lint failures to discover conventions. Do not load documentation for unrelated rules.

Implement the approved change without redesigning it. Format only changed code files with the existing project formatter. Review the scoped diff before escalating validation.

Validate ordinary code work at the global `AGENTS.md` batch boundary: finish a coherent same-kind source batch before targeted lint, type checks, and tests, then fix observed violations before starting another batch. Do not trigger a broad final gate merely because a batch ended; full gates belong to explicitly requested final acceptance or delivery and backend pre-PR validation. Reuse a lint result only while its files, configuration, and relevant environment are unchanged; targeted checks do not replace mandatory final acceptance gates. Repeat a passing check only after a relevant change or newly identified concern. Instruction-only changes use structural documentation checks unless the repository explicitly requires more.

Default to one end-to-end outcome at a time: code, required gates, running
path, and acceptance. Before dependent work, confirm the required package,
runtime, credentials or local service, and acceptance path are available.
Group only work sharing a root cause and validation. After the first ten
completed tasks under this policy, manually review reports for repeated
discovery, duplicate gates, late findings, and unaccepted outcomes before
changing the policy; do not create a recurring automation for that review.

At explicitly requested final acceptance or delivery, NF packages and generated consumers MUST pass the canonical verifier with zero findings and zero suppressions. For an NF upgrade, run separate MCP validation and inspect its nested report; a wrapper exit code is insufficient. Ordinary batches use targeted checks and remain short of final acceptance.

## Feature specifications

Every created or materially changed module or feature MUST have exactly one
current source-of-truth specification at
`<project-root>/spec/<specName>.spec.md`. Its owner updates it with the module
or feature change; it records concrete requirements, contracts and invariants,
not boilerplate. This requirement is prospective and does not apply to
technical, dependency-only or documentation-only work that does not change a
module or feature's behaviour.

### Release preflight

Before any release action, enumerate every release-scoped repository and its owning current worktree. In every in-scope repository, the owning worktree MUST have zero staged, unstaged, and untracked changes, and all release contents, version changes, and manifest changes MUST already be committed in `HEAD`. Verify the intended branch, `HEAD`, and upstream relation for each repository before release.

If any release-scoped owning worktree is dirty, stop and report the exact state. Do not stash, reset, delete, or create incidental unrelated commits to make it clean. Do not bypass this rule by releasing from a clean clone, worktree, or checkout while the owning worktree is dirty. Recheck the same preflight immediately before `publish.sh`, tag creation, package publication, GitHub Release creation, or workflow dispatch. Unrelated dirty repositories outside the release scope MAY remain untouched.

## Handoffs, reporting, and completion

Planner output states goal, scope, decisions, constraints, affected files, acceptance criteria, risks, validation, and an evidence map. It does not implement. Implementers reuse that handoff, rechecking worktree status and referenced targets only. Broad rediscovery is allowed only when the referenced evidence is missing, changed, or contradicted by live state. Implementers report changed files, behavior, checks, deviations, risks, and blockers. Keep handoffs concise; omit transcripts, large excerpts, and unchanged content.

After implementing new code, format only changed code files with the owning
formatter and inspect the resulting diff. Before completion, verify authority,
scoped targets, contracts, error/security/accessibility impact, formatting,
validation, and diff. Stop gathering context once location, behavior,
constraints, affected interfaces, and validation are known. Report decisions,
blockers, deviations, validation, and residual risk without narrating routine
work. State feature completion as code, gates, running, and accepted rather
than a percentage alone.

### Required checkpoints

Before implementation, confirm the request, authority, selected scopes, current referenced target contents, existing worktree state, direct callers, data or security boundary, compatibility expectation, and check that could prove the result. Reuse the planner's evidence map instead of repeating broad discovery. If the task affects stored data, published formats, authorization, asynchronous delivery, recovery, or external systems, record the relevant invariant and rollback or containment before editing. Do not substitute a convenient local observation for the authoritative source.

During implementation, keep each edit attributable to an acceptance criterion. Prefer an existing narrow pattern over a new policy layer. Never bypass a failing quality gate with a suppression, cast, default, disabled check, broad exclusion, or weakened assertion unless the user explicitly authorizes that exact policy change and the plan documents its consequence. Preserve user work, generated ownership, protected resources, and public compatibility.

After implementation, inspect the final diff for accidental scope expansion, stale references, duplicate paths, dead alternatives, unsafe diagnostics, missing cleanup, and unvalidated call sites. A passing command does not excuse a mismatch with the requested behavior. A clean diff does not excuse missing evidence. Completion means the approved result and its justified evidence agree.

The package budget is not a quota: retain unique safety and architecture rules. Target 5,000--8,000 words; hard limits are 8,000 words, 1,900 nonblank lines total, and 230 physical lines per file.

## Stop Condition

Stop implementation immediately when all acceptance criteria are satisfied.
Do not continue with cleanup, refactoring, optimization, or improvements unless explicitly requested.

# Change Budget

Before implementation estimate:

- files modified;
- files created;
- approximate new lines of code;
- new dependencies;
- new public abstractions.

Every new file requires justification.
Every new abstraction requires justification.
Every new dependency requires justification.

# Repository Inspection

Before implementation:

1. locate the relevant feature;
2. inspect neighboring implementations;
3. search for reusable utilities/components/services;
4. identify repository conventions;
5. identify the smallest modification point.

Do not create a new abstraction before checking whether an equivalent mechanism already exists.

# HARD CONSTRAINTS

Violation is not allowed.

- Do not modify files outside task scope.
- Do not add dependencies without explicit permission.
- Do not change public APIs unless required.
- Do not implement functionality outside acceptance criteria.
- Follow the approved plan.

# GUIDELINES

Apply unless there is a concrete reason not to.

- Prefer small functions.
- Prefer composition.
- Prefer existing abstractions.
- Keep naming consistent.

Apply architectural patterns only when they solve a concrete problem present in the current task.

Do not introduce design patterns merely to make the implementation more "architecturally correct".

Do not create an abstraction solely to remove small or incidental duplication.

Prefer small local duplication over an incorrect or premature abstraction.
