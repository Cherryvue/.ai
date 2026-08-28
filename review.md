# Review

## load when

Review or audit requests.

## load with

Load the matching technical scope only.

## rules

### Scope and discipline

Review work is strictly read-only.

Do not:

- edit files;
- apply fixes;
- refactor;
- rewrite code during review;
- change tests;
- modify configuration;
- invent missing context;
- report speculative defects as findings.

Assess the code and behavior that actually exists.

A review finding must identify a violated contract, invariant, requirement, safety property, or externally observable behavior.

Do not report pure stylistic preference unless it creates a concrete:

- correctness risk;
- maintainability defect affecting the contract;
- security problem;
- architecture violation;
- testability problem;
- operational risk.

---

### Evidence first

Every finding must be evidence-backed.

For each potential defect verify:

- exact location;
- relevant control/data path;
- actual behavior;
- expected contract;
- impact;
- whether the condition is realistically reachable.

Distinguish:

- **confirmed finding** — directly supported by source/runtime evidence;
- **risk** — structurally plausible and supported, but dependent on a stated condition;
- **validation gap** — cannot be confirmed from available evidence.

Do not promote a validation gap into a finding.

Do not assume intent when current source, configuration, API contract, tests, or technical scope provides stronger evidence.

---

### Review from public contract inward

Review externally observable behavior before implementation details.

Trace, where relevant:

`input/event -> validation -> authorization -> domain/application logic -> persistence/integration -> output/state/event`

For frontend:

`route/input -> state/form -> API/cache -> permission/scope -> rendered behavior`

For message-driven flows:

`producer -> envelope -> transport -> consumer -> transaction/state -> acknowledgement/publish`

Find the earliest contract violation that explains the defect.

Do not report multiple downstream symptoms as separate root findings when one upstream defect causes all of them.

---

### Severity

Report findings in descending severity.

Use severity based on realistic impact and exploitability/reachability, not code ugliness.

Prefer these categories:

#### Critical

Likely or demonstrated:

- security boundary bypass;
- cross-tenant/cross-identity data exposure;
- credential/secret disclosure;
- destructive data corruption/loss at broad scope;
- unauthorized privileged mutation;
- catastrophic availability failure in a critical path.

#### High

Likely:

- incorrect business-critical behavior;
- transaction/integrity violation;
- serious authorization defect;
- unrecoverable user data loss;
- broken idempotency causing harmful repeated work;
- race/concurrency defect with substantial impact;
- public contract regression affecting major workflows.

#### Medium

Material but bounded:

- incorrect edge/domain behavior;
- recoverable persistence/API failure;
- stale or inconsistent state;
- missing required validation;
- scoped permission/UI defect;
- important accessibility failure;
- missing error/recovery handling causing workflow failure.

#### Low

Real contract issue with limited impact:

- narrow inconsistency;
- minor robustness defect;
- misleading state;
- small accessibility or operational defect;
- test weakness directly allowing a realistic regression.

Do not inflate severity because a defect is difficult to understand.

---

### Required finding structure

Each finding should contain:

1. **Severity**
2. **Exact location**
3. **Finding**
4. **Evidence**
5. **Impact**
6. **Reproduction/trigger**
7. **Minimal remedy**

When relevant also include:

- affected scope;
- tenant/environment implications;
- regression-test boundary;
- uncertainty/assumption.

The remedy describes the smallest correct boundary to change, not a detailed implementation plan.

---

### Exact location

Point to the narrowest useful location:

- file and line/range;
- method/function/class;
- route/endpoint;
- query/mutation;
- schema/migration;
- configuration key;
- test scenario.

If the defect spans multiple files, identify the authoritative origin first and supporting consumers second.

Do not cite a downstream crash site as the primary location if the invalid state originates earlier.

---

### Correctness

Review whether the implementation preserves its declared business and technical contracts.

Check relevant:

- validation;
- normalization;
- mapping;
- null/optional handling;
- default behavior;
- state transitions;
- domain invariants;
- failure propagation;
- boundary conditions;
- ordering;
- pagination/filtering/sorting;
- serialization/deserialization;
- partial updates;
- error semantics.

Look for behavior that is:

- silently accepted when invalid;
- rejected when valid;
- transformed incorrectly;
- lost between layers;
- applied to the wrong entity/scope;
- dependent on incidental ordering.

Do not report hypothetical edge cases with no reachable path or contract significance.

---

### Security

Review security boundaries where the changed/reviewed code touches them.

Check relevant:

- authentication;
- authorization;
- ownership;
- tenant/environment scope;
- sensitive data exposure;
- input validation;
- output filtering;
- injection;
- unsafe rendering;
- secrets/tokens;
- URL/log/storage leakage;
- privilege transitions;
- server-side enforcement.

Frontend visibility checks are not authorization.

Do not treat hiding/disabling a control as a security guarantee.

Do not report generic OWASP-style possibilities without evidence that the reviewed code exposes the relevant boundary.

---

### Tenant, identity and environment isolation

Treat tenant, identity, environment and role transitions as security boundaries.

Verify relevant:

- queries include correct scope;
- cache keys/tags do not cross scope;
- persisted records cannot be read/written across tenants;
- route state does not retain old-scope identity;
- background work carries scope correctly;
- events/messages preserve tenant/environment identity;
- logout/scope switches clear sensitive state;
- denied access cannot reveal protected data indirectly.

Cross-scope leakage should be treated as high or critical depending on exposed capability/data.

Do not report isolation issues without tracing the actual scope propagation path.

---

### Data integrity and persistence

Review changed persistence behavior for:

- transaction boundaries;
- atomicity;
- rollback;
- partial writes;
- uniqueness;
- foreign/domain constraints;
- nullability/defaults;
- migration compatibility;
- ordering;
- conflict/version handling;
- idempotency;
- retry behavior.

Look for cases where failure can leave durable state partially applied or contradictory.

For updates, verify that concurrent writes cannot silently overwrite newer state when the contract requires conflict detection.

For migrations, distinguish:

- migration correctness;
- backward/forward compatibility;
- runtime code compatibility;
- existing-data compatibility.

---

### Async and concurrency

Review asynchronous behavior for:

- stale responses;
- missing cancellation;
- races;
- shared mutable state;
- duplicate work;
- retry overlap;
- lost acknowledgement;
- non-idempotent retry;
- ordering assumptions;
- lock/transaction scope;
- lifecycle cleanup.

A concurrency finding should explain:

- competing operations;
- shared state/resource;
- expected invariant;
- violating interleaving;
- resulting impact.

Do not report generic "possible race condition" without a credible execution path.

---

### Distributed systems and messaging

When applicable verify:

- envelope/schema compatibility;
- producer/consumer agreement;
- tenant/context propagation;
- retries;
- idempotency;
- duplicate delivery;
- acknowledgement/commit timing;
- transaction/outbox behavior;
- dead-letter/terminal failure;
- ordering assumptions.

Do not assume exactly-once delivery.

Check whether an operation remains correct under at-least-once delivery when that is the real transport contract.

Review durable behavior, not only publisher/client call counts.

---

### API and external contracts

Review boundary compatibility for:

- HTTP method/route;
- request shape;
- validation;
- generated contract types;
- status codes;
- response body;
- error shape;
- headers/context;
- cancellation/timeouts;
- backward compatibility.

Do not accept local casts/coercions that hide a real contract mismatch.

When external systems are involved, distinguish:

- local misuse;
- contract mismatch;
- external failure;
- missing resilience.

Do not blame an external dependency without evidence.

---

### Frontend review

Where frontend is involved, assess:

- route correctness;
- URL state;
- form behavior;
- RTK Query/cache ownership;
- stale async results;
- tenant/environment transitions;
- loading/error/empty/denied states;
- permissions;
- accessibility;
- keyboard/focus behavior;
- responsive/overflow behavior;
- localization;
- mutation feedback;
- destructive confirmation.

Do not report visual preference unless it violates a Design System, accessibility, responsiveness, or functional contract.

Do not treat CSS/class differences alone as defects.

---

### Backend review

Where backend is involved, assess:

- transport validation;
- authorization;
- application/domain invariants;
- mapping;
- persistence;
- transactions;
- events;
- idempotency;
- retries;
- error translation;
- scope propagation.

Prefer reporting the authoritative defect rather than duplicate findings in controller/service/repository layers.

---

### Architecture

Report architecture findings only when they violate an established repository/technical-scope boundary or create concrete risk.

Check relevant:

- dependency direction;
- module boundaries;
- public APIs;
- ownership of business rules;
- state ownership;
- duplicate sources of truth;
- generated-code ownership;
- cross-layer coupling;
- unsupported dependency introduction.

Do not report "this could be cleaner" as an architecture finding.

A valid architecture finding must explain what contract is violated and what failure/maintenance risk follows.

---

### Regression risk

Review whether changed behavior can break existing supported flows.

Trace:

- callers;
- consumers;
- shared abstractions;
- public APIs;
- database schema;
- event contracts;
- cache semantics;
- route/query behavior;
- compatibility assumptions.

Look for:

- widened/narrowed validation;
- changed defaults;
- removed fields;
- changed error/status behavior;
- different ordering;
- changed state lifecycle;
- renamed/relocated public symbols;
- migration/runtime mismatch.

Do not report theoretical regressions without identifying an affected consumer or public contract.

---

### Tests

Assess whether tests provide meaningful confidence for the changed risk.

Check:

- relevant public contract is covered;
- repaired bugs have regression coverage;
- validation/error paths are represented;
- authorization/scope behavior is tested when changed;
- persistence/rollback/concurrency behavior is covered when changed;
- integration boundaries are exercised where mocks would hide the defect;
- UI tests verify user-visible semantics where appropriate;
- tests are deterministic enough to trust.

Do not require tests for trivial implementation details.

Do not report missing coverage merely because a line lacks a test; identify the meaningful behavior at risk.

Testing mechanics belong to `testing.md`.

---

### Error and recovery behavior

Review failure handling for:

- correct error mapping;
- preservation of user/data state;
- safe retry;
- rollback;
- terminal failure behavior;
- misleading success;
- silent no-op;
- swallowed errors.

A failure path that reports success or leaves ambiguous durable state is a correctness finding.

Do not treat raw internal errors as acceptable user-facing behavior unless the interface is explicitly developer-facing.

---

### Observability and operations

Only report observability defects when they materially prevent safe operation or diagnosis of the reviewed behavior.

Relevant issues may include:

- missing correlation context at a distributed boundary;
- logging secrets;
- misleading success/failure logs;
- failure swallowed without durable/observable signal;
- retries without terminal visibility.

Do not request logging everywhere.

Observability should support the contract, not become a style requirement.

---

### Sensitive data

Check that reviewed behavior does not expose:

- credentials;
- secrets;
- access/refresh tokens;
- protected personal/business data;
- internal data across tenant boundaries.

Inspect relevant:

- responses;
- logs;
- URLs;
- client storage;
- DOM attributes;
- events/messages;
- errors;
- copied/debug output.

Sensitive-data findings should state exactly where exposure occurs and who can observe it.

---

### Duplicate findings

Do not split one root defect into multiple findings unless each location independently violates a contract and requires a separate remedy.

Prefer:

**one root finding + affected consequences**

over:

- controller finding;
- service finding;
- repository finding;
- test finding

for the same underlying issue.

A missing regression test may be included in the main finding unless it is independently significant.

---

### Minimal remedy

The remedy should identify the smallest authoritative correction.

Prefer:

- restoring the invariant at its owner;
- fixing contract generation rather than adding casts;
- enforcing authorization server-side;
- fixing transaction ownership rather than compensating downstream;
- correcting scope propagation at the shared boundary;
- fixing stale-state ownership rather than layering synchronization effects.

Do not provide a full patch unless explicitly requested.

Do not recommend broad refactors when a smaller correct remedy exists.

---

### False-positive prevention

Before reporting a finding, ask:

- Is the behavior actually reachable?
- Is the expected behavior established?
- Is the code intentionally handled elsewhere?
- Does configuration change the conclusion?
- Does an existing test prove this case is supported?
- Is this merely preference/style?
- Is this duplicated by a stronger root finding?

If material uncertainty remains, report it as a validation gap rather than a confirmed defect.

---

### No-findings case

It is valid to report no findings.

Do not manufacture low-value findings to fill a review.

When no material findings exist, state:

- no confirmed findings;
- what was reviewed;
- any material validation gaps or unverified boundaries.

Do not imply complete correctness beyond the evidence available.

---

### Residual validation gaps

After findings, state material areas that could not be verified, such as:

- runtime-only behavior;
- unavailable external service;
- missing migration state;
- absent integration tests;
- production-only configuration;
- concurrency behavior not reproducible from source;
- generated artifacts unavailable for comparison.

A validation gap is not a defect.

Describe the smallest validation needed to close the gap.

---

### Report format

Report findings first, ordered by severity.

For each finding:

**[Severity] Short finding title**

- **Location:** exact file/function/range
- **Evidence:** concrete source/runtime evidence
- **Impact:** externally meaningful consequence
- **Trigger/Reproduction:** how the defect occurs
- **Remedy:** smallest safe correction

Add regression-test guidance only when useful.

After findings include:

**Residual validation gaps**

- only material unresolved areas.

If there are no findings, say so explicitly and report only residual validation gaps.

Do not lead with a summary that hides the findings.

## done

The review is read-only, evidence-backed, findings-first, severity-ordered, free of speculative/style-only noise, and states residual validation gaps when evidence is incomplete.
