# Agent instruction package

Shared policies, technical standards and reusable Agent Skills. Keep mandatory constraints in context while loading task-specific procedures and standards only when needed.

## Installation

From the package root, install globally:

```bash
bash scripts/install.sh
```

From a consuming project's root, with the package checked out at `.ai/`:

```bash
bash .ai/scripts/install.sh .agents/skills
```

Global installation targets `~/.agents/skills/`; project installation targets `.agents/skills/`. Prefer project installation when projects pin different versions. The installer uses symlinks to maintain one authoritative copy and refuses to overwrite conflicting entries. Keep the source checkout accessible and restart the agent if discovery is stale.

The existing [project bootstrap](project/AGENTS.md) remains required. [agent.md](agent.md) and [project.md](project.md) govern task work even when a skill is explicitly invoked. Without native skill discovery, the router reads the same instructions directly.

## Framework contracts

When work depends on NF or the Design System, load
[framework_contracts.md](framework_contracts.md). Resolve the installed
artifact and query its exact public contract before inspecting framework
source. `nf contract` and `cherryvue-ds contract` are used when available;
older installed versions fall back to their public declarations and documented
exports. Missing or version-mismatched contract evidence is reported as a
blocker, not guessed. Framework owners may inspect their own source for a
recorded contract gap.

## Invoking skills

Codex can select skills implicitly from their descriptions or explicitly through a skill mention such as `$plan-task`. Explicit selection is useful when requesting a particular deliverable, restricting an agent to a role, or executing an approved plan. A mention selects a procedure; it does not grant authority, bypass task sizing or guarantee a separate agent is launched.

A skill is a reusable procedure. Applicable policy determines whether one
agent handles the task or a planner and implementer run sequentially. Direct
execution is the default when the governing instructions allow it. Optional
parallel work requires explicit authorization that covers the proposed roles
and responsibilities.

```text
$write-unit-tests Add coverage for the existing OrderConverter.
$diagnose-defect Investigate duplicate reservation events. Do not edit code.
$code-review Review the current branch against main. Findings only.
$add-subpage-tabled administration/integrations
```

Use natural-language requests when the appropriate procedure is obvious. Name only relevant skills; do not invoke every skill as a checklist.

## Skill catalog

| Skill | When to use | Expected outcome |
| --- | --- | --- |
| [plan-task](skills/plan-task/SKILL.md) | Explicit planning, medium or large/risky tasks, plan revision | Read-only, decision-complete compact/full plan; READY or BLOCKED |
| [execute-plan](skills/execute-plan/SKILL.md) | An approved implementation plan exists | Ordered execution within scope; stop on invalid assumptions |
| [implement-feature](skills/implement-feature/SKILL.md) | New functionality or scoped code change | Smallest correct implementation, validation and final simplicity review |
| [diagnose-defect](skills/diagnose-defect/SKILL.md) | Root cause is unknown or diagnosis only was requested | Evidence, causal chain, impact and safe fix boundary; no repairs |
| [fix-defect](skills/fix-defect/SKILL.md) | Confirmed defect requires repair | Root-cause correction and public-boundary regression coverage |
| [code-review](skills/code-review/SKILL.md) | Diff, architecture, security, correctness or operational audit | Evidence-backed findings ordered by severity; no patch unless asked |
| [simplicity-review](skills/simplicity-review/SKILL.md) | Final implementation check or complexity review | Remove unnecessary in-scope code during implementation; report only during review |
| [write-unit-tests](skills/write-unit-tests/SKILL.md) | Isolated public behavior, converters, complex pure logic | Deterministic unit tests and focused validation |
| [write-integration-tests](skills/write-integration-tests/SKILL.md) | HTTP, persistence, messaging or real application boundaries | Production-composed integration tests, isolated state and contract coverage |
| [review-tests](skills/review-tests/SKILL.md) | Audit existing or newly added tests | Evidence-backed coverage, assertion, fixture and composition findings |
| [nf-module-generation](skills/nf-module-generation/SKILL.md) | Create an NF module according to installed capability | Current NF manual composition or verified legacy generator; contract-checked gates |
| [design-system-module-generation](skills/design-system-module-generation/SKILL.md) | Generate a Design System marker or entity | Previewed artifact with public component contracts |
| [add-subpage-tabled](skills/add-subpage-tabled/SKILL.md) | Add or extend a frontend table subpage | Routed table with a record side panel and verified interactions |
| [framework-upgrade](skills/framework-upgrade/SKILL.md) | Upgrade NF or Design System dependencies | Exact-version comparison, compatibility checks and required gates |
| [validate-deterministic-persistence](skills/validate-deterministic-persistence/SKILL.md) | Changed write intent or persisted-state assertions | Read-only stage and value-provenance audit |
| [validate-transactional-consistency](skills/validate-transactional-consistency/SKILL.md) | Transaction, retry, concurrency or delivery risk | Read-only durable invariant audit |
| [validate-module-boundaries](skills/validate-module-boundaries/SKILL.md) | Changed ownership or dependency boundary | Read-only boundary audit |
| [validate-specification-compliance](skills/validate-specification-compliance/SKILL.md) | Changed public behavior or durable contract | Read-only specification evidence matrix |
| [implement-architecture-rule](skills/implement-architecture-rule/SKILL.md) | NF lint or architecture rule implementation | Single-owner rule, fixtures and public metadata |

### Choosing overlapping skills

- **Plan vs. implementation:** use plan-task to decide the design and execute-plan to carry out an approved design. Use implement-feature as the implementation procedure, not permission to redesign.
- **Diagnosis vs. repair:** use diagnose-defect when the cause is unknown. Use fix-defect when confirmed, or let it apply the diagnostic procedure first.
- **Unit vs. integration:** choose the public boundary that proves the behavior. Unit tests cover isolated logic; integration tests cover real collaboration, security, persistence or transport. Avoid duplicating coverage.
- **Review:** code-review detects evidenced defects; review-tests evaluates test contracts and coverage; simplicity-review checks unnecessary complexity. The final simplicity check remains mandatory for repository changes even if the native skill is not invoked.
- **Risk audits:** select only the audit matching the changed boundary. These semantic procedures complement automatic rules; they do not assert correctness from silence or start another agent.

## Task sizing and workflows

| Class | Workflow |
| --- | --- |
| Small/local | Direct implementation (or fix/test skill), focused validation, final simplicity check |
| Medium | Compact plan, ordered implementation, relevant tests and final checks |
| Large/risky | Full plan, implementation in dependency order, risk-specific validation and final checks |
| Plan only | Read-only planning; stop after the prescribed status marker |
| Diagnosis only | Read-only diagnosis; stop after reporting evidence and fix boundary |
| Review only | Findings and residual risks; no edits unless requested |

The classification rules in agent.md are authoritative. Cross-package public contracts, migrations, durable data, authorization, concurrency, asynchronous delivery, infrastructure, releases and unresolved architecture require the large/risky plan regardless of apparent code size. Explicit Plan Mode remains read-only. Follow the governing stage-selection rules before deciding who executes a plan. Skills run within the assigned role.

## Planning large, multi-stage implementations

Use plan-task to create one decision-complete plan using the full format in [plan.md](plan.md). Put skill assignments inside the existing **Ordered steps** and **Tests and validation** sections rather than adding a competing plan format.

For each meaningful stage specify:

- Affected paths and symbols, expected changes, existing pattern and dependencies on earlier stages.
- Relevant skill names and narrow technical/testing references.
- Contracts and invariants to preserve, expected result and failure or rollback implication where relevant.
- Exact validation command and expected outcome; include applicable `.codex/two-stage.toml` commands verbatim.
- Acceptance criteria and blocking conditions that can be verified before progressing.

Resolve architectural choices in planning, not implementation. The read-only plan provides the evidence map with exact paths and symbols. Load the applicable standards needed for design decisions and record which procedures to use during implementation.

### Example: transactional inventory reservation with asynchronous event publication

Illustrative sequence only. A real plan must replace generic locations and checks with verified repository paths, symbols and runnable commands.

| Stage | Skills | Result / checkpoint |
| --- | --- | --- |
| 0. Design | plan-task | Confirm contract ownership, transaction boundary, idempotency, schema compatibility and failure semantics |
| 1. Schema and persistence | implement-feature | Apply approved schema/repository changes; verify migration path and durable invariants |
| 2. Application behavior | implement-feature | Implement reservation, authorization and atomic state transition; verify existing contracts |
| 3. Event integration | implement-feature + write-integration-tests | Verify approved publication/consumption boundary, routing, retries and idempotency as applicable |
| 4. Public API and tests | implement-feature + write-unit-tests / write-integration-tests | Verify public response, errors, isolation and uncovered pure logic |
| 5. Final validation | review-tests + code-review + simplicity-review | Review, resolve authorized in-scope findings, run planned gates and verify acceptance criteria |

Execute-plan governs the whole implementation after approval, not just an individual stage. The planner decides whether schema, API or event stages are actually needed and their order. Review steps are read-only unless remediation is explicitly in scope; new defects requiring a material plan change block execution. A migration design does not authorize mutation of deployed infrastructure or production data.

### Example planning prompt

```text
$plan-task Create a full read-only implementation plan for transactional
inventory reservations and asynchronous reservation events.

Classify the task using agent.md. Resolve contracts, transaction boundaries,
idempotency, compatibility, security, and recovery from current repository
evidence. In each ordered step specify applicable skills, exact files,
dependencies, expected result, validation command, and stop conditions.
Use the full format from plan.md. Do not implement.
```

### Example execution prompt after approval

```text
$execute-plan Execute the approved plan provided in this conversation.

Follow its ordered steps and skill assignments. Load only relevant standards
for the current step. Verify planned checkpoints before progressing.
Do not redesign or add work. Stop and report the smallest required plan
revision if any material assumption fails. Report checks and residual risks.
```

The approved plan can also be stored at an explicitly chosen path. It is distinct from the feature specification required by agent.md.

### Handoffs and execution

A handoff is a concise transfer of verified decisions and evidence between stages or agents. Carry the approved plan, evidence map, affected paths, completed checks, remaining steps and blockers. Do not copy transcripts or all reference documents into each handoff. Recheck current worktree status and referenced targets; rediscover broadly only when evidence has changed or is missing.

The agent executing the plan follows [plan_execution_rules.md](plan_execution_rules.md). Do not silently skip, reorder or add steps. If execution invalidates a material assumption, stop, explain the failed assumption and request the smallest plan revision. A checkpoint does not itself authorize a new external operation. Do not parallelize dependent steps or introduce separate agent roles merely because multiple skills are listed.

For an ordinary implementation batch, apply the mandatory simplicity review, inspect the scoped diff, and run targeted validation at the batch boundary. A completed batch can still be Partial. At explicitly requested final acceptance or delivery, and before a backend pull request, run all applicable full gates. Preserve NF canonical verifier requirements, including zero findings and suppressions, and formatting requirements for code changes. Stop when acceptance criteria are met.

## Standards and context management

Policies define constraints; skills define procedures; standards define technical requirements. None replaces the others.

| Resource | Purpose |
| --- | --- |
| [agent.md](agent.md), [project.md](project.md) | Mandatory bootstrap, authority, scope, task classification and evidence |
| [testing.md](testing.md) | Testing index; load common and relevant specialized sections and gates |
| [backend_arch.md](backend_arch.md) | Backend index; load applicable naming, layout, boundary and domain-specific rules |
| [frontend_arch.md](frontend_arch.md) | Frontend architecture and accessibility |
| [ops.md](ops.md) | Operational authority, preflight, recovery and post-check |
| [ponytail.md](ponytail.md) | Simplicity policy for code work; excluded for changes to this package |
| [final_simplicity_review.md](final_simplicity_review.md) | Mandatory final change check |

For a converter unit test, load the common testing sections required by the router, the unit/converter section, relevant backend standards and applicable validation gates. Do not load HTTP or integration-specific instructions unless the task also affects those boundaries. For a controller integration test, load both HTTP sections as well as integration and common rules.

Keep skill descriptions concise and distinct. Prefer references to the authoritative standard over duplicating rules in skill bodies. Do not reread unchanged material unnecessarily, but never omit a mandatory scope to save tokens. Once a document enters a session's context, moving to another stage does not guarantee its removal. Native discovery, selective loading and concise handoffs can reduce input context; total savings depend on task, cache, model and reasoning behavior.

## Codex v13 backup

The [portable Codex v13 snapshot](policy-v13/README.md) includes the global
workflow, configured roles, and the two-stage runner. It is an opt-in backup.
The active instruction router does not load it during a task.

## Validation and maintenance

```bash
python3 scripts/validate.py
python3 -m unittest scripts/test_validate.py
```

Run from the package root (or invoke `python3 .ai/scripts/validate.py` from the consuming project). This checks the nineteen skill metadata files, contained references, file limits, and task-selected instruction profiles; it does not judge agent compliance or product code. When adding a skill, update the catalog and validator, keep its name and directory aligned, avoid overlapping triggers, and verify installation in a temporary directory.

Benchmark equivalent tasks with the same model, reasoning level and cache conditions before claiming token savings. Compare input, cached and output tokens, tool calls, task correctness and validation outcomes. See the [Codex skills documentation](https://developers.openai.com/codex/skills) for host-specific discovery and invocation details.

Record framework version/artifact identity, contract queries, spawned agents,
retries, tool calls, output bytes, elapsed time, acceptance, and gate results.
Use medians and ranges over repeated comparable cases; bytes and tool calls are
proxies when token telemetry is unavailable.
