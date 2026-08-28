# Testing

## load when

Tests or validation are planned, reviewed, changed, or run.

## load with

Load the matching technical scope. Load `ponytail.md` for code changes, except when modifying the `.ai/` package.

## rules

### Convention and structure

Follow the repository's established:

- runner,
- naming,
- suffixes,
- directory structure,
- grouping,
- fixtures/helpers,
- validation commands.

Repository conventions always take precedence.

Only when no convention exists:

- make unit and integration tests distinguishable by name or location;
- mirror source layout where practical;
- for TypeScript, prefer `*.spec.ts` for unit tests and `*.integration-spec.ts` for integration tests.

Do not create empty test files or directories.

One test file normally owns one public subject or coherent contract.

Order scenarios approximately:

1. success,
2. validation failure,
3. missing data/dependency,
4. domain-rule failure,
5. persistence/integration failure,
6. unexpected technical failure,
7. meaningful edge cases.

Name tests by condition and externally observable outcome, preferably `when ... should/expect ...`.

Avoid vague names such as `works correctly`, `returns data`, or implementation-specific descriptions.

Tests are executable documentation: optimize for visible intent, not abstraction or minimum line count.

---

### Test body

Use readable **build → operate → check** groups separated by one blank line.

- Keep setup visible.
- Do not add comments merely naming those groups.
- Prefer one execution per test.
- Verify one main behavioral concept per test.
- Split unrelated behaviors rather than combining them with multiple `and` conditions.
- Use branching inside tests only when unavoidable; separate scenarios are usually clearer.

Expected values should be explicit.

Prefer comparing complete:

- objects,
- arrays,
- responses,
- events,
- persisted state,
- durable side effects

instead of isolated fields whenever the full contract is known.

Assert status, exit code, headers, or other contractual metadata separately when relevant.

If several assertions describe one coherent outcome, use the repository's soft-assertion mechanism where available.

Do not use partial matchers or optional access to weaken a test when an exact contract can reasonably be asserted.

---

### Helpers and test data

Create local typed helpers only when repeated setup meaningfully improves readability.

Keep setup inline when used only once or twice.

Helpers should:

- remain local to the tested module/contract where practical;
- have explicit meaningful names;
- expose relevant scenario details;
- not hide important behavior;
- use valid defaults;
- let each test override only what matters;
- avoid shared mutable defaults;
- use named exports where consistent with the repository.

Prefer concrete expected values and domain types.

Do not use `any`, unsafe casts, or other type escape hatches when concrete contracts are available.

Use `unknown` only at a genuine untrusted boundary and narrow it before using it as test/domain data.

Do not build broad generic test frameworks for hypothetical reuse.

---

### Unit tests

Unit tests isolate focused public behavior.

Use real values/objects where cheap and deterministic.

Use simple fakes for collaborators where appropriate and narrow mocks only when interaction itself is part of the contract.

Do not test:

- private methods directly,
- framework internals,
- vendor/library behavior,
- incidental internal calls,
- exact call sequences/counts unless behavior depends on them.

Good unit-test targets include:

- domain rules,
- value objects/entities,
- pure transformations,
- parsers,
- mapping,
- validation,
- focused service behavior,
- deterministic utilities.

Assert public outcomes rather than implementation structure.

---

### Integration tests

Integration tests exercise real controlled composition where the boundary itself matters.

Prefer real:

- application/module wiring,
- framework composition,
- persistence,
- transactions,
- serialization,
- validation pipelines,
- repository behavior,
- inter-layer contracts.

Do not make integration tests unit-like by mocking every collaborator.

Stub/fake only genuinely external boundaries that are:

- remote,
- unsafe,
- costly,
- unavailable,
- or inherently non-deterministic,

and only when the real boundary is not the subject being verified.

Deterministic providers such as controlled clocks or ID generators are acceptable when needed.

Do not duplicate unit coverage unless integration proves additional composition or contractual behavior.

---

### Boundaries and coverage

Coverage means useful confidence, not executed lines.

Prioritize according to blast radius:

- business-critical rules,
- public APIs/contracts,
- validation,
- mapping/serialization,
- authorization,
- error mapping,
- persistence,
- transactions/rollback,
- idempotency,
- concurrency/conflicts,
- events/messages,
- scope/tenant isolation,
- integration points,
- security-sensitive behavior,
- user-visible workflows.

Prefer fewer strong cases over many shallow assertions.

Do not add tests merely to increase percentage coverage.

---

### API, CLI and public response contracts

For HTTP/API/RPC/CLI/message contracts, verify the externally visible result.

Where relevant assert:

- status/exit code,
- contractual headers/metadata,
- complete payload shape,
- validation details,
- safe error representation,
- absence of sensitive fields.

Capture the complete response before asserting where the framework supports it.

Prefer exact expected objects/arrays in contractual order over property-by-property inspection.

Do not inspect individual array elements when the public contract is the complete ordered collection.

Snapshot/file comparison is acceptable only when stable and clearer than explicit expected data.

---

### Parsing and mapping

When parsing/mapping behavior changes, test:

- supported valid forms,
- invalid forms,
- boundary values,
- normalization where contractual,
- lossless round trips when the same contract owns both directions.

A parser/mapping regression should be tested at the public boundary that would have caught it.

---

### Persistence

When affected, verify the relevant combination of:

- persisted values,
- filtering,
- ordering,
- pagination,
- nullability,
- uniqueness,
- commit,
- rollback,
- transaction boundaries,
- scoped isolation,
- optimistic/pessimistic concurrency,
- version conflicts.

Do not replace meaningful persistence integration with mock expectations.

---

### Message/event flow

When affected, cover relevant cases such as:

- valid envelope/message,
- invalid envelope,
- duplicate delivery,
- idempotent handling,
- transient failure/retry,
- terminal failure,
- durable publish/outbox state,
- ordering only where contractually guaranteed.

Do not test incidental broker/client calls when durable externally observable state proves the behavior better.

---

### UI tests

Use the smallest real provider/application stack that preserves the contract being tested.

Prefer user-visible semantics:

- roles,
- accessible names,
- labels,
- text,
- keyboard behavior,
- focus,
- navigation,
- form/input behavior.

Do not assert CSS classes, DOM implementation structure, or framework internals when user-visible semantics prove the same contract.

Cover relevant:

- loading,
- success,
- empty,
- filtered-empty,
- retryable error,
- denied/forbidden,
- destructive confirmation,
- recoverable failure,
- navigation,
- scope/tenant/environment transition.

Accessibility behavior is part of the UI contract.

---

### Regression tests

Any repaired defect with material risk requires a regression test, especially:

- security defects,
- data-loss defects,
- concurrency races,
- parsers,
- authorization,
- transaction/rollback issues,
- externally visible contract regressions.

Place the regression test at the smallest public boundary that would have detected the original defect.

Do not test only the internal implementation that happened to contain the bug.

---

### Determinism

Every test must be deterministic regardless of:

- machine load,
- parallelism,
- execution order,
- local timezone/time,
- host environment.

Control:

- time,
- identifiers,
- randomness,
- environment,
- ordering,
- process state,
- network ports,
- external dependencies.

Prefer:

- controlled/fake clocks,
- deterministic ID providers,
- explicit seeded data,
- stable sorting,
- signals/events/promises,
- health/readiness probes.

Never rely on:

- uncontrolled current time,
- uncontrolled random IDs,
- wall-clock elapsed-time assertions,
- arbitrary sleeps,
- fixed polling delays,
- timeout inflation,
- retry-until-pass loops.

A timeout may bound a wait, but it must not be the synchronization mechanism.

---

### Timers and async synchronization

When fake timers are required, configure and restore them through reliable test lifecycle hooks so an early test failure cannot leak fake-timer state into another test.

Async tests must:

- await observable completion;
- assert rejected work explicitly;
- settle deferred promises;
- clean pending timers/tasks;
- prevent unhandled async work after completion.

Deferred promises should be used only when they help prove:

- ordering,
- cancellation,
- race handling,
- concurrency.

Do not use them as general synchronization machinery.

---

### Isolation and cleanup

Every test owns its state.

It must pass:

- alone,
- in any order,
- alongside parallel tests where supported.

Do not rely on mutable state left by another test.

Clean or restore every modified:

- timer,
- listener,
- subscription,
- connection,
- server,
- worker,
- stream,
- store,
- interceptor,
- cache,
- storage value,
- global,
- environment variable,
- process setting.

Teardown must still occur after a failure.

Do not mutate module/global registries without explicit restoration.

Do not rely on `--runInBand`, `--forceExit`, or similar mechanisms to hide leaked resources or race conditions.

Fix the leak instead.

---

### Infrastructure

Do not hardcode shared network ports when the test can allocate/discover them dynamically.

For service/container-backed integration:

- use readiness/health signals;
- do not synchronize lifecycle through fixed sleeps;
- ensure resources are uniquely scoped where parallel execution is possible;
- clean them deterministically.

Do not rely on arbitrary container stop/start delays.

No test should depend on a real external endpoint, broker, host environment, or network resource when that boundary can reasonably be controlled for the scenario.

---

### Assertions

Assert behavior, not implementation.

Prefer:

- returned values,
- errors,
- durable state,
- emitted domain events,
- persisted records,
- public responses,
- visible side effects.

Avoid:

- private intermediate state,
- irrelevant internal calls,
- implementation structure,
- fragile interaction sequences,
- meaningless assertions.

When the full expected value is known, exact comparison is preferred over partial matching.

Interaction assertions are appropriate only when the interaction itself is contractually significant and no stronger public outcome proves it.

---

### Grouping

Group tests only when grouping clarifies:

- a public method,
- scenario family,
- behavior branch,
- configuration mode.

Avoid deep nested groups that make the actual scenario difficult to identify.

Prefer shallow grouping with explicit test names.

Table-driven tests are useful only when repeated cases share exactly the same behavioral contract and the table is easier to understand than explicit tests.

---

### Failure handling

A failing directly relevant test blocks escalation.

When a test fails:

1. determine whether production code, test code, fixture, environment, or expectation is wrong;
2. fix the root cause;
3. rerun the smallest affected validation;
4. escalate only after it succeeds.

Do not:

- increase timeouts to hide races,
- add retries to hide flakiness,
- weaken assertions to make a test pass,
- skip a failing test without explicit justification,
- force serial execution to hide shared-state defects.

---

### Validation progression

Review the diff and affected public contracts before choosing validation.

Progress from narrowest to broadest:

1. smallest directly affected test/check;
2. affected module/package validation;
3. relevant integration validation;
4. broader repository/public gate only when required by blast radius, release policy, or repository instruction.

Fix failures before escalating.

Do not repeatedly rerun expensive successful checks when nothing relevant changed.

Instruction/document-only changes use structural Markdown/document validation unless repository rules explicitly require more.

Validation effort should scale with the blast radius, not with habit.

---

### Review discipline

Before completion verify:

- naming/location follow repository conventions;
- unit/integration intent is clear;
- no empty test files/directories exist;
- one file owns one coherent public subject;
- scenarios progress from success through meaningful failures/edges;
- each test proves one behavioral concept;
- build/operate/check structure is readable;
- expected values are explicit;
- full contract comparisons are used where practical;
- helpers are local, typed, valid-by-default, and genuinely useful;
- doubles exist only at deliberate boundaries;
- integration tests exercise meaningful real composition;
- changed validation, authorization, transaction, concurrency, event, and scope contracts are covered according to risk;
- security-sensitive responses prove absence of protected data where relevant;
- time/randomness/IDs/environment/ports are controlled;
- no sleeps, wall-clock assertions, timeout inflation, or retry-until-pass synchronization exists;
- fake timers cannot leak between tests;
- every changed global/resource is restored;
- no leaked handles remain;
- regression coverage exists for repaired material defects;
- UI tests cover relevant accessibility and state behavior;
- validation was run from narrowest justified boundary outward.

## done

Tests deterministically prove the public contract at the smallest justified boundary.
