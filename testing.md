# Testing Requirements

These rules apply to every unit and integration test. Tests are short, readable, deterministic, isolated, behavior-focused, and aligned with source structure.

## Files, scope, and order

- Mirror `src/` under `test/`. A test file has the same stem as the source subject and uses `.spec.ts` for unit tests or `.integration-spec.ts` for integration tests.

- Every top-level `describe` in a test file must include `[Unit]` or `[Integration]` in its name according to the test type, for example `describe('createLoggerAdapter [Unit]', () => {`.

- Do not create empty test files/folders or mix unrelated subjects or test types. Prefer one public subject per file; test stable public contracts, not implementation internals. A controller integration specification verifies the complete externally observable HTTP contract; it MUST NOT be replaced with tests of services or handlers that merely reproduce its implementation. Do not test private methods, incidental interactions, internal call sequences, or framework/vendor behavior.

- Test order is mandatory, not stylistic. Within every file and every route `describe`, place all ordinary successful scenarios first, followed by additional valid variants, validation failures, missing resources, tenant-isolation failures, domain/conflict failures, technical failures, and finally edge/boundary cases.

- Never interleave a failing or edge scenario between happy-path tests. A successful HTTP status does not make a boundary scenario a happy path: empty collections, maximum page size, tenant isolation, duplicate keys in another tenant, unchanged unique values, and other boundary conditions remain at the end.

- The coverage lists below define what must be tested; this ordering rule defines where each test must appear.

- Names describe behavior with `when <condition> should/expect <outcome>`; avoid vague names and implementation details.

- Do not duplicate coverage. Every test proves a distinct behavior.

## Test body

- Every test has exactly three groups separated by one blank line: prepare, execute, assert. Add no section comments and no blank line within a group.

- Prepare expected values first, then inputs, doubles, and seed state. Execute one SUT behavior; an immediate repository read-back belongs to the same execute group.

- Verify one assertion concept. When several assertions describe that concept, use `softly` so all failures are reported.

- Keep setup explicit and local. No branching or clever abstractions inside a test; use table-driven cases only for clear repeated variations.

## Helpers and data

- Use at most one module-local `<module>.helper.ts` per tested module, placed beside that module’s tests in the matching `test/` subtree. Use named exports and explicit concrete return types. Keep it small and scenario-revealing; do not create additional module-local helpers, generic test frameworks, or shared support files without an actual cross-module need. Reusable cross-module infrastructure belongs in `test/support/`, never in module data helpers.

- Files named `<module>.helper.ts` may contain only test data constants, valid/invalid fixtures, named data builders, and expected-value constructors. Setup of Nest integration applications, dependency overrides, and infrastructural lifecycle code belong in `test/support/`, not module-local data helpers. Never define classes, Nest modules, providers, event/message handlers, listeners, or other non-data-building constructs in them, including declarations decorated with `@Injectable()`, `@Module()`, or `@OnMessage()`.

- Use explicit, realistic, deterministic named constants. Every identifier,
  timestamp, quantity, code, name, or other domain value passed to a test-data
  builder must be referenced through a named, field-specific constant, including
  values nested inside object, array, constructor, conditional, or computed
  arguments. Never pass a raw string, number, boolean, `null`, or `new Date(...)`
  expression directly or transitively to a builder. Reuse one constant for the
  same semantic value within a file. Named enum members may remain inline because
  they are already constants. Never generate random IDs/timestamps or depend on
  current time, environment state, process state, or test order.

- A default helper returns a complete valid fixture. Entity, DTO, event, and response fixture helpers take no arguments and use explicit `TEST_\\\*` constants; never pass a domain object or accept overrides. Create descriptive named, parameterless variants for different states instead of numeric suffixes.

- Keep setup inline when used only once or twice. Helpers must expose scenario intent, not hide it.

- Test helper signatures and data contain no `any`, `unknown`, or `undefined`; use concrete types and the project's nullability rules.

- Prefer static fixture resources to dynamically generated files.

## Assertions

- Store the value under test in `const actual` before asserting. Store every structural expectation in `const expected` during prepare; never build it inline inside `toEqual`, except for response fixtures loaded with `loadResponseFixture()`.

- Use `toBe` for primitives and identity, and `toEqual` for complete objects, arrays, domain values, and DTOs.

- Every positive mock-call argument assertion uses `toHaveBeenNthCalledWith` with an explicit one-based call position. Never use `toHaveBeenCalledWith`, and never pair `toHaveBeenNthCalledWith` with a separate `toHaveBeenCalledTimes`; use `toHaveBeenCalledTimes` only when the call count itself is the contract and the arguments are intentionally irrelevant.

- Compare full ordered arrays and full response payloads. For integration contracts, store exact, scenario-named JSON files under `test/resources/<module>/{request,response,response-error}/`; load request fixtures and assert response/error bodies with the repository’s canonical file-contract utilities. Assert every controlled Snowflake ID, timestamp, and other deterministic value exactly; NEVER normalize, strip, mask, or replace these fields before comparison. Do not inspect individual elements/fields, use partial matchers, optional chaining, or snapshots when an explicit full expectation is practical.

- Assert observable public behavior: returned values, errors, state, events, persistence, transactions, authorization, tenant isolation, and visible side effects. Prefer boundary integration tests where they prove real collaboration; use unit tests for converters and genuinely complex behavior not already verified at the public boundary. Do not assert private steps, framework behavior, irrelevant calls, or exact call counts unless the contract requires them.

- Every application behavior that emits a message must use a call-through spy on the real `MessagePublisher#send` and compare the complete emitted message plus its routing key at its explicit call position. Do not assert the call count separately and do not add a test-only receiving handler to verify delivery; transport delivery is owned by the messaging dependency.

- For HTTP/RPC/CLI/message responses, capture the response, assert status/metadata separately, then compare the complete payload. Create endpoints verify `Location`; list endpoints verify `x-total-count`, `x-per-page`, and `cache-control: no-cache`, and by-ID reads verify `cache-control: no-cache`.

## Unit tests

- Isolate one small unit. Avoid network, database, and filesystem access unless that boundary is the subject.

- Never make a collaborator, dependency, test double, or test-support component the subject under test. Test-only `@OnMessage()` recording handlers are allowed only when the declared subject is the local messaging integration boundary; application emitter tests must not register them.

- Prefer real cheap values, then fakes, then narrowly scoped mocks at external boundaries. Do not mock value objects, pure utilities, or every dependency by default.

- Do not test private methods, framework internals, or third-party library behavior.

- Instantiate through interfaces and constructor DI; keep the dependency graph minimal.

### Converter tests

- Use one public converter per mirrored `<converter>.spec.ts` file. Name the root suite `describe('<Converter> [Unit]')`, create a fresh converter in `beforeEach`, and group cases under `describe('convert')`.

- Prepare the complete expected output first from a deterministic fixture or expected-value helper independent of the converter, then prepare the input. Execute one `convert(input)` call and compare the complete returned value with `toEqual`.

- Cover every mapped field, including nested values, identifiers, tenant IDs, and timestamps. Add cases for distinct mapping behavior such as nullable/optional fields or variants; keep the ordinary all-fields case first.

- Use real inexpensive converter collaborators where practical; mock only external boundaries. Assert the output mapping, not private steps, builder calls, or collaborator call counts.

- Event converters assert the complete event value. Test event publication and routing separately through the real messaging integration path.

## Integration tests

### Production application and security composition

- Every application-level controller integration suite MUST import the production `AppModule` statically and compose the real application from `imports: [AppModule]`. Do not reconstruct a reduced application from controllers, services, or test modules, and do not use `jest.requireActual` as a substitute for ordinary static imports.
- Apply the same validation-pipe configuration, global prefixes, exception mapping, authentication, authorization, tenant resolution, guards, middleware, interceptors, and security-sensitive bootstrap behavior as the production application. Reuse the production bootstrap configuration where feasible; explicit duplication is permitted only where the framework or a validation constraint requires it. Never disable a security boundary just to make a test pass.
- Keep one `IntegrationTestContext` instance per integration specification, created in `beforeAll` and torn down in `afterAll`. In every `beforeEach`, the FIRST context operation MUST be `await ctx.createContext({ imports: [AppModule] })`; resolve the repository, publisher and all other production dependencies from `ctx.app` after that operation. The integration Jest project MUST initialize one controlled PostgreSQL container for the run and build one canonical template database by applying every production migration. Each context owns an isolated PostgreSQL database cloned from that verified template before every test and removes it during teardown. Database cleanup must cover the complete database, including tables, indexes, constraints, and schema objects; deleting only application rows is insufficient. The dedicated migration-runner integration specification MUST continue to verify the production migration path independently in a separate temporary database on the shared PostgreSQL server.
- Run integration persistence against controlled real backing services (for example, Testcontainers and a real database engine) instead of mocked repositories or persistent local services. Test data and state must not leak between tests. Use dynamic ports, observable readiness checks, and deterministic cleanup.
- Obtain the actual `IdGenerator` and `DatetimeProvider` from the production DI container. Set narrowly scoped `jest.spyOn(provider, 'next')` and `jest.spyOn(provider, 'now')` outputs in `beforeEach`, with explicit production-format Snowflake IDs and realistic UTC timestamps. Spies control outputs on real DI-resolved providers; they MUST NOT replace these providers or alter other behaviors. Restore the spies after each test.
- Treat the production DI context as the sole source of resolved application collaborators. Do not use `overrideProvider`, mock repositories, replace the publisher, or bypass production bootstrap for application integration tests. An isolated integration test of a specific transport adapter may use its own documented boundary-specific fixture, but is not a substitute for application integration coverage.

- Use real framework composition, persistence, and collaborators. Do not mock message publishers, HTTP clients, repositories, or other collaborators. Only narrowly scoped output-control spies on real DI-resolved `IdGenerator` and `DatetimeProvider` instances are permitted by default.

- Application emitter integration tests stop at the real `MessagePublisher#send` boundary. Use a call-through spy and do not replace the publisher with a mock.

- Event-handler integration tests must exercise that flow through the real messaging path. Publish the complete input event through `MessagePublisher#send` with its production routing key; never invoke the handler's `handle` method directly.

- Event-handler integration tests wait with `waitUntil` for the handler's observable application effect. Use a bounded timeout and never an unconditional delay.

- Assert a production message handler through its observable application effects. When it emits another message, verify the complete output message and routing key only through a call-through spy on the real publisher; do not add another test-only receiving handler.

- Use `requestFactory()` rather than raw supertest. Override tenant headers on the existing request with `.set('x-tenant-id', value)`.

- Import test infrastructure through `@test-lib/\\\*` and production code through `src/\\\*`. Tag integration suites with `[Integration]`.

- Use the repository’s canonical `loadAsJson()` and `loadResponseFixture()` file-contract helpers for request and response comparisons. Compare response bodies inside `soft.check` with `expect(actual.body).toEqual(loadResponseFixture(path))`; never pass `soft` or the response body to `loadResponseFixture()`. Store scenario-named request, response and error contracts under `test/resources/<module>/{request,response,response-error}/`. Assert complete JSON without masking controlled IDs, UTC timestamps, tenant IDs or other deterministic fields. No snapshots or partial-body assertions may substitute for a complete stable JSON contract.

- Seed state only through domain repository contracts. Never call an application service, command handler, or HTTP endpoint to prepare another SUT. Read persisted state back through the repository.

- Every controller suite implements the applicable baseline below. A scenario may be omitted only when the endpoint does not expose that behavior, not because another layer has a unit test for it.

## Required controller integration coverage

### Every controller route

- Happy path: assert the exact success status, required headers, and complete response payload.

- Tenant boundary: use the same resource identity from another tenant. By-ID and mutation routes return 404; list routes return an empty page; the test must prove no foreign state was exposed or changed.

- Invalid path input: every SnowflakeId path parameter has a non-SnowflakeId case returning 400 with the complete error payload.

- Failure contract: every expected 400, 404, or 409 asserts both status and complete error payload. A mutation failure also reads the repository and proves state is unchanged.

- Side effects: successful mutations read through the repository and compare the complete persisted domain object. When two records exist, prove only the target changed. Every message emitted by the route must be captured through the real messaging integration and compared as a complete message according to the assertion requirements above.

### Create controller

Every create endpoint covers:

1\\. Valid payload with all fields: 201, `Location`, complete response, and complete persisted object.

2\\. Valid payload with required fields only when optional fields exist: omitted values normalize to `null` or their documented defaults in both response and persistence.

3\\. Missing required fields: 400 with no persisted resource.

4\\. Empty body: 400 with no persisted resource.

5\\. Invalid values: one named case per distinct validation rule category used by the DTO, including format, enum/range, and length boundaries; combine fields in one fixture only when they exercise the same validation outcome.

6\\. Every required foreign resource missing: one 404 case per dependency, with no resource created.

7\\. Same-tenant uniqueness conflict: 409 with the existing resource unchanged and no second resource.

8\\. Tenant-scoped uniqueness: the same business key in another tenant still permits creation and cannot overwrite the foreign record.

If the endpoint has no optional fields, foreign references, or uniqueness rule, omit only the corresponding inapplicable item.

### Retrieve-by-ID controller

Every by-ID endpoint covers:

1\\. Existing resource: 200, `cache-control: no-cache`, and complete response.

2\\. Missing resource: 404 with complete error payload.

3\\. Resource owned by another tenant: 404 with the same public error shape as missing.

4\\. Invalid SnowflakeId: 400 with complete error payload.

When one controller exposes several by-ID routes, apply the four cases to each distinct route contract.

### List controller

Every pageable list endpoint covers:

1\\. Existing resources: 200, complete stable ordered page, `cache-control: no-cache`, `x-total-count`, and `x-per-page`.

2\\. No resources: 200, complete empty page, and zero-count pagination headers.

3\\. Resources only in another tenant: the same empty response and headers, without foreign data.

4\\. Custom page and page size: correct slice, ordering, total count, and per-page header; include a non-first page so offset behavior is exercised.

5\\. Requested page size above the configured maximum: capped body size and capped `x-per-page`.

6\\. Default ordering: seed records in a different order and assert the documented stable order.

7\\. Every supported filter field: matching and non-matching values produce the complete expected page. Use named table cases or a focused helper so each field remains visible in test output.

8\\. Combined filters: only records satisfying the documented conjunction/disjunction semantics are returned.

9\\. Every supported sort field in ascending and descending directions; include a multi-field sort with tied primary values.

10\\. Filtering, sorting, and pagination combined in one case to verify pipeline composition and tenant scope.

11\\. Unsupported filter field, unsupported sort field, malformed filter, and invalid sort direction: separate 400 cases with complete error payloads.

For a non-pageable list, omit pagination-only cases but retain non-empty, empty, tenant isolation, stable ordering, and every exposed filter/sort contract.

### Update controller

Every update endpoint covers:

1\\. Valid payload with all mutable fields: 200, complete response, and complete persisted object including deterministic `updatedAt`.

2\\. Required-fields-only or minimum valid payload when optional mutable fields exist: omitted values follow the documented update semantics.

3\\. Immutable or forbidden field supplied: 400 and the complete original resource remains unchanged.

4\\. Missing required fields and empty body when the contract requires a body: separate 400 cases with unchanged persistence.

5\\. Invalid values: one named case per distinct DTO validation category, with unchanged persistence.

6\\. Missing target: 404 and no resource created.

7\\. Target owned by another tenant: 404 and the foreign resource remains unchanged.

8\\. Invalid SnowflakeId: 400 with unchanged persistence.

9\\. Same-tenant uniqueness or business conflict: 409 and all involved resources remain unchanged.

10\\. Unchanged unique value on the target itself: update succeeds when the uniqueness rule permits it.

Omit conflict, immutable-field, or optional-field cases only when that contract does not exist.

### Remove controller

Every remove endpoint covers:

1\\. Existing removable resource: 204, empty body, and repository read-back proves absence.

2\\. Two resources exist: only the target is removed and the other complete object is unchanged.

3\\. Missing target: 404 with no state change.

4\\. Target owned by another tenant: 404 and the foreign resource remains present and unchanged.

5\\. Invalid SnowflakeId: 400 with no state change.

6\\. Domain rule prevents removal: 409 and the complete resource remains unchanged.

Omit the 409 case only when the domain defines no removal guard.

## Implementing controller integration tests

- Create one integration spec per controller and group scenarios by route. Order `it` blocks strictly as: ordinary happy path → other normal valid variants → validation/400 → missing dependency or target/404 → tenant isolation → domain conflict/409 → technical failure → edge and boundary cases. Finish every earlier group before starting the next, including inside nested `describe` blocks and `it.each` tables.

- In `beforeAll`, create exactly one `IntegrationTestContext`. In every `beforeEach`, first call `await ctx.createContext({ imports: [AppModule] })` to replace the context's isolated PostgreSQL database with a fresh clone of the canonical migrated template database, then resolve real repositories and deterministic DI providers from `ctx.app`, configure narrow ID/time spies, and create the tenant-scoped request factory. Restore spies in `afterEach` and tear down the context in `afterAll`.

- Build `expected` before seed data. Seed the minimum state directly through repositories. Use a named helper for every alternate tenant, ID, state, unique key, timestamp, or business status.

- Load requests, expected HTTP responses and errors from exact, descriptive JSON fixtures under `test/resources/<module>/{request,response,response-error}/`. Never normalize controlled IDs or timestamps. Reuse an error fixture only when the public error contract is intentionally identical.

- Execute the HTTP request and any immediate repository read-back in the single execute group. Convert repository `Option` values explicitly before assertion.

- Wrap status, headers, payload, and persistence checks in one `softly` block. Compare complete values; do not replace persistence verification with response-only assertions.

- For every failed mutation, capture the complete pre-existing expected object before execution and compare it with repository state afterward. Also verify absence of a newly created record where applicable.

- Use `it.each` only for simple filter, sort, or validation variants. Give each row a behavior-revealing case name and keep expected fixture, status, query/payload, and expected headers explicit.

## Determinism and cleanup

- Never assert elapsed wall-clock time or synchronize with `sleep`, `setTimeout`, fixed polling, or interval delays. Use events/promises, health checks, ready probes, or fake timers.

- Configure fake timers in `beforeEach` and restore real timers in `afterEach`; always close timers, intervals, subscriptions, servers, containers, and open handles.

- Never increase timeouts, use `--runInBand`, or use `--forceExit` to hide leaks or races. Fix the cause.

- Use dynamic ports. Do not coordinate Docker lifecycle with fixed delays.

- No shared mutable state or cross-test dependencies. Every test and file passes alone and in arbitrary order.

- Production code exposes no test-only `reset\\\*`, `clear\\\*`, or `flush\\\*` API. Obtain fresh injectable instances instead.

## Grouping and coverage

- Use at most a root `describe` plus one nested level unless deeper grouping has a concrete readability benefit.

- Prioritize business rules, public APIs, architecture boundaries, failure mapping, and integration points. Do not chase coverage with shallow tests.

- Run the narrowest relevant scope: prefer a named test function, then one test file, and at most the affected module.

## Test execution scope

- Prefer one named test function when one behavior changed: `npx jest <test-file> --testNamePattern="<test name>"`.

- Use `npx jest <test-file>` when the change affects several cases in one file.

- Use a module-scoped path or pattern only when the change spans multiple test files in that module.

- Never run repository-wide tests, a full unit or integration suite, coverage, bare `jest`, `npm test`, `pnpm test`, or another broad test command unless it is required by the task, repository instructions, or the approved validation plan. Communicate its exact scope before running it.

- A successful narrow test does not authorize expanding the test scope. Run a broader suite only when required by the task, repository instructions, or the approved validation plan; do not request repeat approval for that already-authorized gate.

## Build-check gate

- For ordinary code batches, complete the coherent source edits first, then run targeted lint, type checks, and tests at the batch boundary. Do not run `pnpm build-check` merely because `src/` or `test/` changed.

- At explicitly requested final acceptance or delivery, and before a backend pull request, the declared final-gate owner runs the repository's full `pnpm build-check` and other required gates. A strict two-stage wrapper runs its configured `required_commands` when explicitly invoked; its implementer does not duplicate them.

- Fix observed errors without suppressing, ignoring, downgrading, or weakening rules or assertions. If a final gate has not run or fails, record the exact state and leave acceptance pending.

## NF architecture, lint, and quality gate

- All source and test files MUST comply with the repository's canonical NF architecture rules, ESLint configuration, formatting, and TypeScript checks. Test presets may exempt `typed-identifier-name` where the canonical NF configuration expressly permits it; do not add ad-hoc suppressions in test files.
- NF verification is complete only with **zero findings and zero suppressions**. Do not add `eslint-disable`, TypeScript error suppressions, NF suppressions, exclusions, weakened lint rules, or skipped checks to obtain a green result. Fix the underlying source or test violation instead.
- Ordinary batches use targeted checks. At explicitly requested final acceptance or delivery, and before a backend pull request, run canonical `nf verify` and the required build and test gates. A green targeted test is evidence for its scope, not final acceptance.
- Report the exact commands actually executed, whether each gate passed, and any gate not executed. Never claim compliance based solely on an unexecuted checklist.

## Validation ownership

- Assign focused checks and final gates separately. When the strict wrapper
  owns final validation, keep the exact contract commands in its final list.
- Avoid equivalent checks across owners. Reuse a result while its files,
  configuration, and relevant environment stay unchanged. After a correction,
  follow the owning gate's validation requirements.
- Keep full validation logs locally and pass the failed command and relevant
  output to the implementer for an in-scope correction.

## Delivery state and session limits

- Report a feature as `code`, `gates`, `running`, and `accepted`; a percentage
  does not substitute for an unfinished activation or acceptance check.
- Before dependent work, confirm the required package/runtime and acceptance
  path are available. Finish one result before starting an unrelated one unless
  the work shares a root cause and validation.
- A time-bounded session reserves its final 20 percent for validation and
  handoff. A required gate left unfinished makes the stage partial.
- After ten completed tasks, review available reports for repeated discovery,
  duplicate gates, late quality findings, and unaccepted features before
  changing this policy again. This is a manual review, not a scheduled job.
