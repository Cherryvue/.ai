# Agent package

This is the selected instruction package after user and platform instructions. Normative words have their usual force: MUST is mandatory, SHOULD needs a concrete task reason to differ, and MAY is optional.

## Bootstrap and precedence

Before task work, load the applicable platform-discovered instruction chain, then read this file and all of `project.md`. Platform and explicit user instructions win over this package. Within this package, this file governs operation; `project.md` governs evidence and discovery; technical scopes govern their subject; `testing.md` governs validation; and `plan.md` governs plan structure. A lower rule never silently overrides a higher rule.

Verify required paths and authority before acting. Missing instructions, conflicting evidence, unavailable required roles, unclear authority, concurrent target edits, or an unresolved material decision are stop conditions. Read a governing document completely when it says so; otherwise search headings first and read the narrowest relevant range.

## Router

Load matching scopes only. Use installed skills for procedures; if unavailable, read the same instructions directly from this package. Skills never override mandatory policies. Read indexes before specialized sections.

| Task | Required scope |
| --- | --- |
| Planning | `skills/plan-task/SKILL.md` |
| Approved plan | `skills/execute-plan/SKILL.md` |
| Figma design, library, reconciliation, or prototype work | `figma_workflow.md` |
| Design System or `wms-ui` work and their consumers | `design_system_wms_workflow.md` |
| Code implementation | `skills/implement-feature/SKILL.md` |
| Diagnosis | `skills/diagnose-defect/SKILL.md` |
| Review | `skills/code-review/SKILL.md` |
| Operations | `ops.md` |
| Backend / frontend | `backend_arch.md` / `frontend_arch.md` |
| Tests or validation | `testing.md` |
| Using, extending, reviewing, or upgrading a framework dependency | `framework_contracts.md` |
| Creating an NF module through installed capability or authorized manual composition | `skills/nf-module-generation/SKILL.md` |
| Generating a Design System module | `skills/design-system-module-generation/SKILL.md` |
| Creating or extending a table subpage with a record side panel | `skills/add-subpage-tabled/SKILL.md` |
| Upgrading NF or the Design System | `skills/framework-upgrade/SKILL.md` |
| Operational responsibility-based classes or their contracts | `responsibility_based_naming.md` |
| Audit prepared write intent and independent state expectations | `skills/validate-deterministic-persistence/SKILL.md` |
| Audit durable transitions, transactions, retries or delivery | `skills/validate-transactional-consistency/SKILL.md` |
| Audit changed module ownership or dependency boundaries | `skills/validate-module-boundaries/SKILL.md` |
| Audit changed behavior against its owning specification | `skills/validate-specification-compliance/SKILL.md` |
| Implement or extend an NF architecture or ESLint rule | `skills/implement-architecture-rule/SKILL.md` |
| Completing any repository change | `final_simplicity_review.md` |

For testing, always read layout, body, fixtures, assertions, determinism, coverage and execution sections when writing or reviewing tests; read build and NF gates whenever applicable. For backend, read naming, layout and boundaries when implementing backend code, and every section governing affected contracts, storage, integrations or boundaries. Load both technical scopes only for genuine cross-cutting work. Never apply `ponytail.md` to changes to this package. Planning is read-only. Read `plan.md` for the plan format. For mixed Figma
and code work, load the matching technical scope for the code portion. For
Design System or `wms-ui` code, load the matching technical and testing scopes.
If the task also changes Figma, load both design workflows.

## Task sizing and orchestration

Classify a repository change before work. Explicit Plan Mode or a plan-only request stays read-only and uses the compact or full format below.

- **Small/local:** implement directly when one user-indicated package has known ownership and an existing pattern, the files and focused validation are narrowly bounded, and no risk flag applies.
- **Medium:** everything not small/local or large/risky. Use a compact plan.
- **Large/risky:** for cross-package public contracts, migrations or durable data, authorization or security, concurrency or asynchronous delivery, infrastructure or external state, destructive work, release work, or unresolved architecture, use a full plan and ordered implementation.

Risk flags override apparent simplicity. Ambiguous classification defaults to large/risky. Planning starts in the user-indicated package and inspects outside it only for a directly required instruction, contract, producer, or consumer; record each exception in the plan.

The global workflow owns stage selection when applicable. When it requires
stages, use the configured planner and implementer sequentially. The
coordinator owns scope, risk and final review. The planner owns technical
discovery. The implementer verifies the referenced evidence, makes the change,
and runs focused checks. The strict wrapper owns final validation. It uses
its instruction inventory for integrity and follows this router for task reads.

When the governing instructions allow direct execution, one agent plans,
implements and validates by default. Skills are procedures executed within
the assigned role. Delegate only when applicable instructions require it or
the user explicitly authorizes the roles and count. For optional parallel
work on exceptionally large tasks, request that authorization before
launching agents and state the benefit and responsibilities.

Diagnose a failure before retrying. Make at most two corrective retries for the same command/step, root cause or diagnostic identifier, and affected location. Resolve in-scope failures directly; reuse the implementer when a separate stage applies. A material evidence change stops execution for the smallest plan revision; a retry limit never waives a quality gate.

## Context and tools

Start with the task and mandatory package context. Escalate only for a named uncertainty: direct code or contract, relevant historical decision, neighboring consumer, then broad analysis as a last resort. Search before reading; inspect symbols, filenames, references, manifests, and maps before opening long files or directories. Do not recursively explore merely for confidence, reread unchanged material, or duplicate established discovery. A plan's evidence map must name the exact paths and symbols needed for implementation. Discover ownership, entry points, direct consumers, existing patterns, worktree state, and validation once per task; reuse those findings while their evidence remains unchanged. Every additional search must resolve a named uncertainty. Stop discovery once the implementation and its proof are clear.

Use historical memory only when it can materially change a decision. Make one precise query, retrieve at most five relevant observations, prefer decisions and constraints over conversation history, and never treat memory as a substitute for live evidence. Keep command output scoped: filter logs, histories, directories, generated material, and failures to the useful rows; rerun an overbroad command with narrower filters. Request matching symbols and bounded excerpts rather than entire source files, directory trees, or logs; complete reads explicitly required by instructions remain mandatory. Batch independent lookups and avoid emitting content already established in the task context.

Keep this file as the operational router and put subject-specific requirements in their owning scopes. Maintain one authoritative statement of each rule; reference it instead of copying it across package files. Load only mandatory bootstrap files and directly matching scopes. Do not add a separate agent role for planning or implementation by default. Token savings never waive safety rules, required reads, acceptance criteria, or validation gates.

## Workflow and validation

Before changing a target, confirm the plan fits current files, inspect status, preserve unrelated work, identify callers/consumers and interfaces, and define the smallest justified validation. Before the first code edit, resolve the effective ESLint configuration for the target files, including inherited presets and file-specific overrides. Read the relevant custom-rule guidance and concise valid examples; inspect a rule implementation only when its required behavior remains unclear. Write compliant code from the first edit instead of relying on lint failures to discover conventions. Do not load documentation for unrelated rules.

Implement the approved change without redesigning it. Format only changed code files with the existing project formatter. Review the scoped diff before escalating validation.

For ordinary code work, follow the global `AGENTS.md` batch boundary: complete same-kind source edits and direct consumers before targeted lint, type checks, and tests. Fix observed violations before the next batch; do not trigger broad gates because a batch ended. Full gates remain mandatory at explicitly requested final acceptance or delivery and before a backend pull request, under one owner. Reuse a lint result only while its files, configuration, and relevant environment are unchanged. Repeat a passing check only after a relevant change or a newly identified concern. Instruction-only changes use structural documentation checks unless the repository explicitly requires more.

Keep one end-to-end outcome in view and confirm the runtime and acceptance
path before dependent work. Batch work that shares a cause and proof. For
time-bounded work reserve the final 20 percent for validation and handoff.
Review repeated discovery, duplicate gates, late findings and unfinished
acceptance manually after the first ten completed tasks under the policy.

At explicitly requested final acceptance or delivery, NF packages and generated consumers MUST pass the canonical verifier with zero findings and zero suppressions. For an NF upgrade, run separate MCP validation and inspect its nested report; a wrapper exit code is insufficient. Ordinary batches use targeted checks and remain short of final acceptance.

## Feature specifications

Every created or materially changed module or feature MUST have exactly one
current source-of-truth specification at
`<project-root>/spec/<specName>.spec.md`. Its owner updates it with the module
or feature change; it records concrete requirements, contracts and invariants,
not boilerplate. This requirement is prospective and does not apply to
technical, dependency-only or documentation-only work that does not change a
module or feature's behaviour.

### Release authority

Never publish or create remotes, tags, or pull requests without explicit user authorization. Increase only the patch version unless the user explicitly directs a minor or major release. A change or release never authorizes updating downstream projects; migrate a consumer only when the user separately places it in scope.

### Release preflight

Before any release action, enumerate every release-scoped repository and its owning current worktree. In every in-scope repository, the owning worktree MUST have zero staged, unstaged, and untracked changes, and all release contents, version changes, and manifest changes MUST already be committed in `HEAD`. Verify the intended branch, `HEAD`, and upstream relation for each repository before release.

If any release-scoped owning worktree is dirty, stop and report the exact state. Do not stash, reset, delete, or create incidental unrelated commits to make it clean. Do not bypass this rule by releasing from a clean clone, worktree, or checkout while the owning worktree is dirty. Recheck the same preflight immediately before `publish.sh`, tag creation, package publication, GitHub Release creation, or workflow dispatch. Unrelated dirty repositories outside the release scope MAY remain untouched.

## Handoffs, reporting, and completion

A plan states goal, scope, decisions, constraints, affected files, acceptance criteria, risks, validation, and an evidence map. Planning remains read-only. The implementing agent reuses the plan and rechecks worktree status and referenced targets only. For staged work, pass the complete request, later constraints, compact preflight and verbatim approved plan. Each assigned agent stays within its role. Broad rediscovery is allowed only when the referenced evidence is missing, changed, or contradicted by live state. Report changed files, behavior, checks, deviations, risks, and blockers; keep handoffs concise when they are needed.

After implementing new code, apply the owning formatter before targeted validation and inspect the resulting diff. Before completion, verify authority, scoped targets, contracts, error/security/accessibility impact, formatting, validation, and diff. Stop gathering context once location, behavior, constraints, affected interfaces, and validation are known. Report decisions, blockers, deviations, validation, and residual risk without narrating routine work. Report feature state as code, gates, running, and accepted.

### Required checkpoints

Before implementation, confirm the request, authority, selected scopes, current referenced target contents, existing worktree state, direct callers, data or security boundary, compatibility expectation, and check that could prove the result. Reuse the planner's evidence map instead of repeating broad discovery. If the task affects stored data, published formats, authorization, asynchronous delivery, recovery, or external systems, record the relevant invariant and rollback or containment before editing. Do not substitute a convenient local observation for the authoritative source.

During implementation, keep each edit attributable to an acceptance criterion. Prefer an existing narrow pattern over a new policy layer. Never bypass a failing quality gate with a suppression, cast, default, disabled check, broad exclusion, or weakened assertion unless the user explicitly authorizes that exact policy change and the plan documents its consequence. Preserve user work, generated ownership, protected resources, and public compatibility.

After implementation, inspect the final diff for accidental scope expansion, stale references, duplicate paths, dead alternatives, unsafe diagnostics, missing cleanup, and unvalidated call sites. A passing command does not excuse a mismatch with the requested behavior. A clean diff does not excuse missing evidence. Completion means the approved result and its justified evidence agree.

The package budget is not a quota: retain unique safety and architecture rules. It counts the instruction files an agent loads for a task and excludes `README.md`, which documents installation and skill selection for people rather than instructing a task. Target 5,000--8,000 words; hard limits are 8,000 words, 1,900 nonblank lines total, and 230 physical lines per file.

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
