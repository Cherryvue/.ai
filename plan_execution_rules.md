# Plan Execution Rules

The approved plan is an implementation contract.

The agent MUST:

1. execute steps in the specified order;
2. implement only work described by the plan;
3. not add additional implementation steps;
4. not change architecture during implementation;
5. not expand task scope;
6. not perform unrelated cleanup.

If implementation reveals that the plan is incorrect:

STOP.

Do not silently change the plan.

Instead describe:

- what assumption was incorrect;
- why the current step cannot be completed;
- the smallest required plan modification.
