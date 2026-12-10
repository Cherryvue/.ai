# Plan Execution Rules

The approved plan is an implementation contract.

For affected durable steps, recheck only planned write-stage, transaction, failure and state invariants. Reuse unchanged evidence; a material change to prepared intent, public contract or rollback behavior stops execution for the smallest plan revision.

Reuse the planner's dependency identity and contract keys. Recheck only when
the relevant version, artifact, referenced file, configuration, or direct
contract has drifted. Do not broaden discovery after an unchanged handoff.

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

A missing, mismatched, or materially incomplete public contract is a blocker
or a documented narrow framework-owner exception; it never authorizes a guess
or an unrecorded new implementation step.
