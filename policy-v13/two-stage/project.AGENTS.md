<!-- BEGIN CODEX TWO-STAGE PROJECT -->

## Codex two-stage project contract

Use `codex-two-stage run --repo .` for medium and large/risky repository
changes selected by the global risk-based workflow. Its project contract applies
in full whenever the wrapper is used.
When a controller prompt explicitly identifies the current process as its
planner or implementer stage, the process is already inside that workflow and
must perform its assigned stage directly, without recursively invoking the
wrapper or delegating to another agent.
The versioned contract is `.codex/two-stage.toml`. Its required validation
commands are mandatory and must appear verbatim in the planner output. Final
validation runs independently, without network access, after implementation.
Do not edit `.codex/runtime/`; it contains per-run evidence and locks.

Required validation commands:
{{VALIDATION_COMMANDS}}

Use the effective instruction chain and each applicable `.ai` router. The
planner owns technical discovery and the implementer confirms its referenced
evidence. Assign each planned check to one owner. The implementer runs focused
checks and the strict wrapper runs all required final gates from the project
contract. An in-scope correction can reuse its approved plan.

<!-- END CODEX TWO-STAGE PROJECT -->
