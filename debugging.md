# Debugging

## load when

Diagnosis-only work or incident investigation.

## load with

Load the matching technical scope. When a fix is requested, add `testing.md`; add `ponytail.md` only for requested code implementation or a code fix outside the `.ai/` package.

## rules

### Scope and discipline

Diagnosis-only work is read-only.

Do not:

- edit code/configuration/data;
- apply speculative fixes;
- refactor while investigating;
- suppress errors;
- weaken validation;
- restart/reset state merely to make the symptom disappear;
- patch a symptom before understanding its cause.

Start from the current repository/runtime state, not assumptions or stale documentation.

The goal is to identify:

- what is failing;
- where it first becomes incorrect;
- why it becomes incorrect;
- what is affected;
- the smallest safe boundary for a fix.

---

### Evidence first

Prefer evidence in roughly this order:

1. reliable reproduction;
2. current runtime state;
3. logs/traces/errors;
4. actual source and configuration;
5. persisted/message/network data;
6. environment/runtime differences;
7. documentation;
8. assumptions.

Clearly distinguish:

- **fact** — directly supported by evidence;
- **inference** — best explanation of observed evidence;
- **hypothesis** — plausible but not yet verified;
- **gap** — information required to confirm or reject a hypothesis.

Never present an inference as an established fact.

Quote or reference the exact relevant:

- error,
- state,
- value,
- request,
- event,
- configuration,
- code path

when it materially supports the conclusion.

---

### Reproduction

Establish the smallest reliable reproduction before broad investigation whenever possible.

Record:

- triggering input/action;
- expected behavior;
- actual behavior;
- environment/scope;
- relevant state/preconditions;
- whether failure is deterministic or intermittent.

Reduce the reproduction while preserving the failure.

Do not assume two similar-looking failures have the same cause.

If reproduction is unavailable, use the strongest observable production evidence and explicitly state the limitation.

---

### Trace from symptom to source

Trace the complete relevant data/control path rather than inspecting only the failing line.

Follow, as applicable:

`entrypoint -> caller -> validation -> transformation -> domain logic -> persistence/external boundary -> response/event/state`

Inspect both:

- who produces the incorrect value/state;
- who consumes it.

Find the earliest point where actual behavior diverges from the expected contract.

A failure location is not automatically the root cause.

For every suspicious value, determine:

- where it originated;
- where it changed;
- whether that change was valid;
- which contract should have prevented the invalid state.

Search callers/usages before making conclusions about isolated code.

---

### Hypothesis-driven debugging

Form small falsifiable hypotheses.

For each serious hypothesis identify:

- supporting evidence;
- contradictory evidence;
- the observation/check that would confirm or reject it.

Prefer checks that eliminate whole classes of explanations.

Do not accumulate speculative causes without testing them against evidence.

When several hypotheses remain possible, rank them by evidence rather than intuition.

---

### Compare working and failing states

When possible, compare the failing case with the nearest known-working case.

Compare only relevant differences, including:

- input/payload;
- persisted data;
- tenant/environment/user scope;
- configuration;
- feature flags;
- versions/builds;
- dependencies;
- permissions;
- headers/context;
- timing/order;
- external service behavior.

Do not attribute causation to a difference merely because it exists.

A correlation becomes useful only when it explains the observed control/data flow.

---

### Environment and configuration

Verify effective runtime configuration, not only committed defaults.

Check relevant:

- environment variables;
- secrets/credentials presence without exposing them;
- generated configuration;
- deployment values;
- feature flags;
- runtime/package versions;
- database/schema/migration state;
- network/service endpoints;
- tenant/environment identity;
- timezone/locale where relevant.

When environments differ, identify the smallest difference capable of explaining the failure.

Do not recommend changing configuration until the causal relationship is established.

---

### Data and persistence

When persistence is involved, inspect the actual relevant durable state.

Verify, where applicable:

- stored values;
- nullability/defaults;
- schema/migration compatibility;
- filtering/sorting/pagination;
- transaction boundaries;
- commit/rollback behavior;
- uniqueness;
- version/concurrency fields;
- tenant/scope isolation.

Distinguish:

- invalid input;
- valid input transformed incorrectly;
- invalid persisted state;
- correct state read incorrectly;
- stale/cached state.

Do not repair production data during diagnosis-only work.

If bad historical data is part of the root cause, identify separately:

- how it was created;
- why it was accepted;
- how current code behaves when reading it.

---

### Async and concurrency

For intermittent, ordering, or state-race failures, reconstruct the temporal sequence.

Inspect:

- request/event ordering;
- cancellation;
- stale responses;
- retries;
- duplicate delivery;
- idempotency;
- transactions;
- locks;
- optimistic concurrency;
- shared mutable state;
- cache invalidation;
- lifecycle cleanup.

Do not explain a race condition only with "timing issue".

Identify:

- the competing operations;
- the shared resource/state;
- the required ordering/invariant;
- the actual ordering that violates it.

Avoid adding sleeps or timeout increases as diagnostic conclusions.

---

### Distributed and message-driven systems

Trace correlation/identity across service boundaries.

Follow:

- request/message ID;
- correlation/trace ID;
- entity ID;
- tenant/environment;
- topic/queue;
- producer;
- consumer/group;
- retry/dead-letter path;
- durable state change.

Distinguish:

- producer failure;
- transport failure;
- consumer failure;
- duplicate delivery;
- delayed delivery;
- ordering assumption;
- contract/schema mismatch;
- commit/acknowledgement problem;
- downstream persistence failure.

Do not assume exactly-once behavior unless the actual infrastructure/contract guarantees it.

Determine which component owns the violated invariant.

---

### API and external boundaries

At an external boundary compare the actual contract on both sides.

Verify relevant:

- method/topic/operation;
- URL/routing;
- request/envelope shape;
- headers/context;
- serialization;
- validation;
- response/error mapping;
- status/code;
- timeout/cancellation;
- version/schema compatibility.

Do not blame an external dependency until evidence shows the local request was valid and the external boundary violated its contract.

Likewise, do not hide an external contract mismatch by coercing/casting data locally.

---

### Frontend diagnosis

When frontend behavior is involved, trace:

`route/input -> component/form state -> query/cache -> API -> rendered state`

Inspect:

- browser/runtime errors;
- network request/response;
- route/query parameters;
- form state;
- RTK Query/cache state;
- tenant/environment context;
- permission state;
- loading/error/empty transitions;
- stale async responses;
- responsive/overflow behavior when relevant.

Distinguish a rendering problem from an incorrect server/API contract.

Do not diagnose UI behavior solely from static JSX when runtime state is relevant.

---

### Backend diagnosis

When backend behavior is involved, trace:

`transport -> validation -> application/domain -> persistence/integration -> output`

Inspect:

- input normalization;
- authorization;
- domain invariants;
- mappings;
- transaction boundaries;
- persistence queries;
- events;
- retries/idempotency;
- error translation.

Find where the invalid state first enters or escapes a boundary.

Do not patch transport/error mapping if the actual defect originates in domain or persistence logic.

---

### Logs, traces and observability

Use observability to answer a concrete question.

Do not treat log volume as evidence quality.

Prefer logs/traces containing:

- stable identifiers;
- scope;
- operation;
- state transition;
- meaningful error context.

Correlate events across components before inferring sequence.

Be alert to misleading logs caused by:

- asynchronous output ordering;
- retries;
- duplicated handlers;
- stale processes;
- different instances;
- different tenant/environment scope.

Do not request logging of credentials, tokens, secrets, or unnecessary personal/sensitive data.

---

### Root cause

Separate:

- **symptom** — visible failure;
- **trigger** — input/event exposing it;
- **root cause** — underlying defect that permits the failure;
- **contributing factor** — condition making it more likely/severe;
- **missing safeguard** — validation/invariant/test/monitoring that should have caught or prevented it.

A good root cause explains all major observed evidence without requiring unrelated assumptions.

Prefer the deepest actionable cause within the system's ownership boundary.

Do not call a transient exception, null dereference, 500 response, failed query, or bad UI state the root cause unless it actually explains why the invalid condition existed.

---

### Blast radius

Determine what else may be affected by the same violated contract.

Check:

- callers/consumers;
- shared abstractions;
- similar workflows;
- other tenants/environments;
- persisted historical data;
- cached state;
- queued/in-flight messages;
- retries/background jobs;
- public/API contracts.

Do not assume the blast radius equals the reproduction case.

Also avoid speculative system-wide impact without evidence.

Classify affected scope precisely where possible.

---

### Safe fix boundary

Even during diagnosis-only work, identify where the eventual fix belongs.

Prefer the earliest authoritative boundary that can enforce the correct invariant without duplicating responsibility.

State:

- fix location;
- invariant/contract to restore;
- affected callers/data;
- migration/cleanup implications if any;
- compatibility concerns;
- whether defensive handling is also required downstream.

Do not propose fixes in multiple layers merely to hide the same defect.

Do not recommend a broad refactor when a smaller correct boundary exists.

Requested code implementation belongs to `ponytail.md`, except when modifying the `.ai/` package.

---

### Regression test

Identify the smallest test boundary that would have caught the defect before release.

Specify:

- triggering condition;
- expected externally observable behavior;
- appropriate unit/integration/API/UI/message boundary.

A repaired material bug should normally receive a regression test at the public boundary that exposes the violated contract.

Do not merely test the exact internal line that happened to fail.

Testing mechanics belong to `testing.md`.

---

### Incident-specific considerations

For active incidents prioritize evidence that determines:

- current user/system impact;
- whether impact is ongoing;
- whether data integrity/security is at risk;
- whether the failure propagates;
- whether retry/reprocessing worsens the situation.

Separate:

- containment;
- root-cause diagnosis;
- permanent repair.

Diagnosis must not confuse temporary containment with resolution.

If evidence suggests data corruption, cross-tenant leakage, authorization bypass, or destructive retry behavior, explicitly identify the risk boundary before discussing normal recovery.

---

### Stop conditions

Stop expanding the investigation when evidence is sufficient to explain:

- the reproduction/symptom;
- the first incorrect state transition;
- the violated invariant;
- the root cause;
- the affected scope;
- the safe repair boundary.

Do not recursively inspect unrelated subsystems after the causal chain is established.

If evidence is insufficient, report the exact unresolved gap and the smallest observation required to close it rather than guessing.

---

### Report format

A completed diagnosis should concisely contain:

1. **Observed behavior** — expected vs actual.
2. **Evidence** — decisive facts.
3. **Root cause** — causal explanation.
4. **Contributing factors** — only when relevant.
5. **Blast radius** — known/potentially affected scope.
6. **Safe fix boundary** — where and what should change.
7. **Regression coverage** — test that should prevent recurrence.
8. **Open gaps** — only unresolved material uncertainty.

Do not provide generic debugging advice when task-specific evidence is available.

## done

The conclusion is evidence-backed, separates facts from inference, identifies the first violated invariant and root cause, defines the blast radius, and points to the smallest safe next change and regression boundary.
