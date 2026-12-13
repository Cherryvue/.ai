# Planning

## load when

Planning or plan-revision work.

## rules

Stay read-only. Ground the plan in current repository evidence, resolve implementation choices before handoff, and do not write production code or delegate design judgment. Aim for 200–400 words on medium work, 400–800 on large work and 800–1,500 when risk warrants it. Include the evidence and decisions the implementer needs to act. The final content is `PLAN_STATUS: READY` or `PLAN_STATUS: BLOCKED`.

Use the task class in `agent.md`. Small/local work normally has no plan unless Plan Mode or plan-only was explicitly requested. Medium work uses the compact format. Large/risky work uses the full format. Include every applicable `.codex/two-stage.toml` validation command verbatim in the final list. List implementer-owned focused checks separately and give each command one owner. A staged handoff names the current files, existing pattern, direct consumers, focused checks, final-gate owner, and feature state required for acceptance; the implementer rechecks these references rather than rediscovering broadly.

For affected mutations, identify known inputs, genuine acquisition and write stages, first store call, prepared fields, validation-only reads, atomic conditions, transaction participation, failure/rollback and observable state. For changed public behavior, identify the exact owning specification, contract and tests. Include only relevant risk evidence, not a universal checklist.

## Compact format

Use these sections, in order, for medium work and requested small/local plans:

```markdown
# <Plan title>

## Goal and scope
- Goal: <outcome>
- In scope: <paths or package>
- Out of scope: <preservation boundary>

## Evidence
- `<path[:symbol]>` — <current fact and any narrow exploration exception>
- Dependency evidence identifies resolved package/version/origin and relevant public contract entry IDs; record a contract gap or framework-owner source exception explicitly.

## Affected files and exact changes
- `<path[:symbol]>` — <add/change/remove/preserve and expected result>

## Ordered steps
1. `<location>` — <mechanical change, existing pattern, validation>

## Tests and validation
1. `<command>` — expected: <success>

## Acceptance criteria
- [ ] <measurable result>

## Blockers
None

PLAN_STATUS: <READY|BLOCKED>
```

## Full format

Use these sections, in order, for large/risky work. Include compatibility, migration, security, concurrency, idempotency, failure handling, rollout, or recovery only when relevant to the task.

```markdown
# <Plan title>

## Goal and scope
- Goal: <outcome>
- In scope: <paths or packages>
- Out of scope: <preservation boundary>

## Evidence and decisions
- `<path[:symbol]>` — <verified fact>
- Dependency evidence identifies resolved package/version/origin and relevant public contract entry IDs.
- Decision: <selected approach and why>
- Assumptions or open questions: <none or exact blocker>

## Affected files and exact changes
- `<path[:symbol]>` — <add/change/remove/preserve, contract, and compatibility>

## Ordered steps
1. `<location>` — <mechanical change, existing pattern, expected result, failure/rollback implication, validation>

## Relevant risks and compatibility
- <migration, security, concurrency, idempotency, failure, rollout, or recovery requirement>

## Tests and validation
1. `<command>` — expected: <success>

## Acceptance criteria
- [ ] <measurable result>

## Blockers
None

PLAN_STATUS: <READY|BLOCKED>
```

## done

Stop after a decision-complete plan whose final marker is `PLAN_STATUS: READY` or `PLAN_STATUS: BLOCKED`.
