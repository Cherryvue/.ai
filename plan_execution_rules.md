# Plan Execution Rules

The approved plan is an implementation contract.

The agent MUST:

1. execute steps in the specified order;
2. implement only work described by the plan;
3. not add additional implementation steps;
4. not change architecture during implementation;
5. not expand task scope;
6. not perform unrelated cleanup.

If implementation reveals a material plan error:

STOP.

Do not silently change the plan.

Instead describe:

- what assumption was incorrect;
- why the current step cannot be completed;
- the smallest required plan modification.

A local correction is allowed when it preserves the approved scope, public
contract, risk class, and acceptance criteria; report it with the result. A
changed scope, public contract, security/data invariant, or risk class returns
to the planner before further implementation. For an in-scope check failure,
return the failed command and relevant evidence to the implementer. Reuse
the approved plan and rerun affected focused checks after the correction.

For ordinary same-kind cross-module changes, follow the global `AGENTS.md`
batch boundary: complete the approved coherent source batch before targeted
type, lint, or architecture checks. Do not insert per-module or automatic
full gates. Required full validation remains mandatory at explicitly
requested final acceptance or delivery and before a backend pull request;
until then, report targeted evidence and leave acceptance pending.
