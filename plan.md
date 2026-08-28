# Planning

## load when

Planning or plan-revision work.

## load with

Load each matching technical scope; query Cavemem only when decision-relevant history can change the plan.

## rules

Stay read-only. Ground every required field in repository evidence; resolve choices before handoff. Required sections cannot be omitted: use `None — <reason>` only when inapplicable. Optional sections may be omitted. Do not write production code, imply a redesign, or delegate design judgment. Use this exact top-level order; the status marker is the final content of every plan.

Evidence cites an exact path, symbol/section, command result, or bounded log fact; label inference as inference. Name the selected approach and why alternatives are rejected whenever more than one valid implementation path exists. Affected-file rows identify exact symbols and preservation requirements. Each ordered step is atomic and states what must not change, failure result, compatibility/rollback implication, and the test that proves it. Validation commands include their working directory, exact invocation, expected successful outcome, and any intentionally unrun command with reason. `READY` means no remaining executor decision or missing authority; `BLOCKED` names the exact missing state/authority and affected step. Never use READY to mean “implementation can discover the rest.”

````markdown
# <Plan title>

## Handoff

### Goal
<required>

### Task interpretation
<required>

### Scope
- In scope: <required>
- Out of scope: <required>

### Success criteria
- <required>

## Current behavior and evidence

### Verified facts
- <required fact with source>

### Repository evidence
- `<path[:line]>` — <required relevance>

### Relevant history
<optional; decision-relevant Cavemem/history only>

## Decisions and assumptions

### Decisions
- <required resolved implementation decision>

### Assumptions
- <required; use `None — verified directly` when empty>

### Unresolved questions
<optional; READY plans have none requiring implementer judgment>

## Affected files and symbols

| Location | Symbol/section | Add/change/remove/preserve | Reason |
| --- | --- | --- | --- |
| `<path>` | `<symbol or section>` | `<action>` | `<reason>` |

## Public contracts and flows

### Public APIs, interfaces, types, schemas, and events
<required; `None — no public contract change` when inapplicable>

### Data flow
<required; `None — no runtime data flow change` when inapplicable>

### Control flow
<required; `None — no runtime control-flow change` when inapplicable>

## Ordered implementation plan

### Step 1 — <atomic result>

`<location> -> <required change> -> <existing reference/pattern> -> <expected result> -> <validation>`

- Location: `<exact path and symbol/section>`
- Required change: `<add/change/remove/preserve>`
- Existing reference/pattern: `<exact path/symbol or authoritative contract>`
- Expected result: `<observable state>`
- Validation: `<exact command/check and expected success>`

<!-- Repeat strictly ordered atomic steps. No unresolved design decisions. -->

## Migrations and compatibility

### Migration
<required; `None — <reason>` when inapplicable>

### Backward compatibility
<required>

### Rollout and rollback/recovery
<required>

## Safety and failure behavior

### Security
<required>

### Concurrency
<required; `None — <reason>` when inapplicable>

### Idempotency
<required; `None — <reason>` when inapplicable>

### Failure modes
- `<failure>` -> `<handling, observable result, recovery>`

## Test plan

| Test location | Scenario | Contract proved |
| --- | --- | --- |
| `<path>` | `<scenario>` | `<expected behavior>` |

## Validation commands

1. `<exact command>`
   - Expected: `<successful outcome>`

<!-- Include every .codex/two-stage.toml command verbatim when present; maximum 20 non-empty commands, each <=4096 characters. -->

## Acceptance criteria

- [ ] <required measurable criterion>

## Blockers and open issues

### Blockers
<required; `None` for READY, exact blocker for BLOCKED>

### Open issues
<optional; never delegate implementation decisions>

PLAN_STATUS: <READY|BLOCKED>
````

## done

Stop after a decision-complete plan whose final marker is `PLAN_STATUS: READY` or `PLAN_STATUS: BLOCKED`.
