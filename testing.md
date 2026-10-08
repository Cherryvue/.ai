# Testing

## Load when

Tests or validation are planned, reviewed, changed or run. Load the matching
technical scope; load `ponytail.md` for code changes other than `.ai` policy
edits.

## Purpose and convention

Tests are short, readable, deterministic, focused, maintainable executable
documentation. Follow repository runner, naming, layout, fixtures, helpers and
mandatory commands. When no convention exists, use `*.spec.ts` for units and
`*.integration-spec.ts` for integration. Do not create empty test files or
directories, or broad reusable test frameworks without a current need.

Name files for their tested subject or behaviour, and keep unit and integration
tests distinguishable. Mirror the source structure in `test/` or colocate tests
when that is the repository convention; do not flatten unrelated tests. A file
normally covers one public subject or concept, with public contracts preferred
over internals.

Name each test by condition and externally observable outcome: `when ... should
...`, `when ... expect ...`, or `should ...`. Avoid vague or implementation-only
names.

Order scenarios from happy path through validation, missing data, domain,
persistence and unexpected technical failures, then edge cases. Use shallow
grouping only when it improves clarity: a root group plus one nested level
maximum unless a deeper level has a documented reason.

## Test body, data and assertions

Each test has exactly three code groups separated by one blank line: build
(input, state, expected values and subject), operate (one execution), and check
(the outcome). Do not label those groups with inline comments or add blank lines
inside them. Test one behaviour concept at a time; split unrelated success and
failure rules. Prefer small explicit setup, concrete meaningful values and
readable local helpers over procedural tests, branching, magic values or clever
abstractions. Use table-driven tests only when simple repeated variations become
clearer.

Build first prepares the necessary subject and collaborators, then expected
domain, result or error values, then an expected event, and finally input or
request fixtures and scenario-specific clients. An expected value depending on
an input MAY follow that input, but no `expected*` value may be created after an
operation. Operate begins with the public HTTP or method call, followed by
persistence observations in execution order. Read an `Option` as
`actual*Option = await ...`, then `actual* = O.toUndefined(actual*Option)`.
Check contains only `expect`, `softly`, and runner matchers. Do not use manual
`throw new Error`, `if` guards, or `try/catch` in `it` or `test` callbacks to
improve a failure message; let an exact expectation show the difference. Assert
rejected promises with `await expect(promise).rejects...` and synchronous
exceptions with `expect(action).toThrow...`. Do not replace a guard with `!`, a
cast, optional chaining, or a weaker matcher. This rule applies to test bodies;
fixture and integration-infrastructure helpers MAY throw to report invalid
fixtures or failed initialization.

Use at most one module-local `*.helper.ts`; use named exports and keep it small,
scenario-revealing and local.
Keep one-off setup inline. Builders default to valid data and may customise only
scenario data; they MUST NOT accept provider-override bags or invoke Nest
provider overrides. Shared helpers may expose constants, valid/invalid data,
builders, setup, expected values, and (for unit tests only) narrowly scoped
factories for fakes or runner-native mocks.

Assert complete observable contracts whenever known: full payload and ordered
arrays, status or exit code, headers or metadata, returned errors, events and
durable side effects. Capture a response before asserting it; do not hide
failure context in inline callbacks. Do not select individual array items unless
indexing itself is the contract. Prefer behavioural outcomes, not private
intermediates, incidental call counts, framework/vendor behaviour, private
methods or implementation structure. Use the project soft-assertion mechanism
for several assertions of one behaviour when available. Do not weaken exact
contracts with partial matchers, optional access, `any`, unsafe casts or
arbitrary assertions. Snapshots or file comparisons are allowed only when stable
and clearer than explicit expectations.

Assign complex or repeatedly used expected models, arrays, primitives and
events to a dedicated `expected*` variable. Reserve `actual*` for observations
read from persistence; name HTTP responses semantically, for example
`warehouseResponse`. A simple literal or one-time property read MAY be used
directly. Use observed values on the left of assertions, for example
`expect(actualWarehouse).toEqual(expectedWarehouse)`. When one behaviour has
more than one synchronous check, use `softly` from `@cherryvue/nf-cli/testing`
to aggregate them. Capture Supertest responses and assert status, headers and
body separately; chained Supertest `.expect(...)` is forbidden. Compare a
fixture response inline in its soft assertion, for example
`soft.check(() => expect(warehouseResponse.body).toEqual(assertWithFile('warehouse/response/warehouse.response.json')))`,
rather than assigning a one-use `expectedResponse` variable.

### Integration request and event contracts

- `requestFactory` returns a native Promise. Use `async`/`await` exclusively; do not use `.then(...)` or `.catch(...)` in specs.
- For published messages, spy directly on the real `publisher.send`, clear it in the relevant `beforeEach` with `jest.mocked(publisher.send).mockClear()`, and assert `expect(publisher.send).toHaveBeenCalledWith(topic, expectedEvent)`. Do not retain a detached `jest.spyOn(..., 'send')` variable or clear it inline in a scenario.
- Establish existing resources needed by update, delete, conflict, read, pagination, or tenant-isolation scenarios through the real repository's `save` or `insertMany`; use the saved value as `expected*` where useful. Reserve HTTP POST setup for tests of the create endpoint itself.
- Assert HTTP contracts directly and separately: status, tenant header, `page`, `pageSize`, `Location`, and every other applicable header or response metadata.
- Prefer `toEqual` for values. `toBeDefined`, `toBeInstanceOf`, and other semantic identity/type matchers remain appropriate.
- Build typed expected domain models and events with their builders. Do not write raw full-model object literals in test bodies.
- Unit tests use small named module helpers for repeated request bodies and expected values; export those helpers when a second spec needs them.

Set asynchronous test timeouts once with `testTimeout` in `jest.config.ts`.
Do not pass timeout arguments to test hooks or individual tests. Each controller
integration file declares one `let request: RequestFactory` and creates it once
in `beforeEach` after application startup with
`requestFactory({ basepath, tenantId: TENANT_ID, httpServer: ctx.app.getHttpServer() })`; reuse
it in every test. The request factory owns the base path and tenant header.
Resolve real datetime and ID-generator providers from DI and set their narrow
`jest.spyOn(..., 'now'|'next')` deterministic values in `beforeEach`. Use
`assertWithFile('module/response/scenario.response.json')` directly in the
file-contract assertion.

Every root `describe` ends with `[Integration]` or `[Unit]` to identify its
test type.

Integration applications import the production `AppModule` statically; do not use
`jest.requireActual` for ordinary imports. Each integration spec declares
`let ctx: IntegrationTestContext`, creates one context instance in `beforeAll`,
and first calls `await ctx.createContext({ imports: [AppModule] })` in every
`beforeEach`. The context initializes resources once and resets the complete
schema and migrations on every call. Pass real `imports` and, when needed, real
`providers`; resolve every dependency from `ctx.app`, including the real
publisher through `ctx.app.get<MessagePublisher>(MESSAGE_PUBLISHER)`. Call
`await ctx.teardown()` in `afterAll`. Integration applications reproduce
production validation-pipe and security bootstrap steps. Explicit repetition is
allowed when a validator requires a literal call in the production composition
root. Place reusable multi-module integration tools in `test/support`; keep
module helpers limited to module resources and module-specific access. Use
Testcontainers and real controlled dependencies, never provider overrides,
substitutes, Kafka containers for publication assertions, or persistent local
services. Spy on the real DI-resolved publisher instead. Narrow spies on real DI-resolved
datetime and ID providers are allowed solely to control their outputs.

Store integration request, response and response-error contracts in
`test/resources/<module>/{request,response,response-error}/` as scenario-named
JSON files. Load exact contracts with `assertWithFile(pathToJsonFile)` and
compare their exact response values. Do not normalize IDs or timestamps
controlled through DI; validate those values exactly.

NF verification ends only with zero findings and zero suppressions. Test structure and source formatting remain subject to the canonical ESLint configuration. `typed-identifier-name` remains enforced in production code but is disabled in test presets; do not add a test suppression for it.

## Test selection

Controllers SHOULD be covered by full integration tests through the real HTTP
boundary, Nest composition and controlled backing services. Each controller has
its own integration specification in the matching `test/` module structure; do
not combine multiple controllers in one large integration suite. Integration
tests use Supertest and a small `requestFactory` around the real application.

Prefer integration coverage over unit coverage. Unit-test only converters,
genuinely complex uncovered business rules, and a narrow static or runtime
contract proof required by repository tooling that integration cannot prove.
Such a proof proves only that contract; it never replaces controller integration
coverage or permits redundant handler/service tests. Do not test services or
handlers whose behaviour is covered indirectly by controller integration tests.
Do not test framework, third-party or private-method behaviour.

NF AST-required request-validation proofs retain the exact
`expect(transformed).resolves` and `expect(transformed).rejects` matcher shape.

Integration tests exercise real collaboration, composition, persistence,
transactions, serialization, authorization and boundary contracts where
applicable. They MUST NOT fake dependencies, use provider overrides or mock
away the boundary under test. When a successful command publishes a message,
spy directly on the real `publisher.send` and assert the emitted message; do
not add a dedicated test-only handler. Unit tests isolate their permitted
subject: use real values when cheap, and use the runner's native mock facility
for genuine collaborators. Do not mock value objects or pure utilities, or
assert brittle call sequences.

For every applicable HTTP contract, cover success, required-field validation,
expected exception mapping, returned headers, pagination, sorting and filtering.
Cover tenant scope, owner access and isolation explicitly, including tenant B
attempting to read tenant A data and the resulting visibility or rejection.
Prioritize public contracts, trust boundaries, persistence and rollback,
authorization/scope isolation, idempotency, concurrency, messages/events and
user-visible workflows. Parser, mapper and converter tests cover valid, invalid
and boundary forms plus contractual normalization or round trips. Persistence
coverage includes relevant values, ordering, uniqueness, nullability,
pagination, rollback, scopes and conflicts. Place a regression at the public
boundary that would have caught its broken contract. Coverage measures
confidence, not line percentage: prefer fewer meaningful tests to shallow
coverage chasing.

## Determinism and isolation

Control clocks, IDs, randomness, locale/timezone, environment inputs, process
state, ordering, network, storage, queues and external services. Use controlled
clocks and ID generators, explicit seeded data and stable sorting where needed. Never
depend on real endpoints, host state, fixed ports, uncontrolled current time or
IDs, arbitrary delays, mutable global/module registries, execution order,
`--runInBand` or force-exit to hide leaks. Restore unavoidable global mutations.

Every test prepares its own state, cleans up automatically or explicitly, passes
alone and in random order, and has no hidden shared mutable fixtures or
cross-test dependency. Synchronize asynchronous work through an observable
completion—returned promise, event, message or durable state—not a timeout; a
timeout may only bound a wait. Concurrent flows prove the intended
ordering/invariant and clean up all resources.

Use realistic, causally ordered UTC dates. IDs must use the production format;
where the system uses Snowflake IDs, use decimal unsigned 63-bit values. Module
helpers hold shared constants used by their builders and integration
specs. Use `TENANT_ID` directly without local aliases; reserve `OTHER_TENANT_ID`
for an explicit cross-tenant access scenario. Add further identifiers only for
records that must coexist in that scenario. Integration tests reset the entire
ephemeral database schema by drop/recreate and rerun migrations in `beforeEach`,
then use async/await for every
operation and assert persistence, headers, responses and events exactly.

## Review and validation

Before accepting a test file, verify its type/name/location, source mirroring,
single subject, scenario order, three-group body, one-concept scope, full
behavioural assertions, deterministic isolated data, local readable helpers and
meaningful boundary coverage. Confirm integration tests add composition value
without mocks and unit tests remain within the allowed narrow scope.

Validate progressively: static/diff reasoning, focused affected check, module
boundary or integration, then the broadest gate justified by blast radius or
policy. Run mandatory repository gates verbatim. Do not repeat an expensive
successful check without a relevant change. Report commands actually run and
environment-dependent gates not run.
