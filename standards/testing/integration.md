## Integration tests

### Production application and security composition

- Every application-level controller integration suite MUST import the production `AppModule` statically and compose the real application from `imports: [AppModule]`. Do not reconstruct a reduced application from controllers, services, or test modules, and do not use `jest.requireActual` as a substitute for ordinary static imports.
- Apply the same validation-pipe configuration, global prefixes, exception mapping, authentication, authorization, tenant resolution, guards, middleware, interceptors, and security-sensitive bootstrap behavior as the production application. Reuse the production bootstrap configuration where feasible; explicit duplication is permitted only where the framework or a validation constraint requires it. Never disable a security boundary just to make a test pass.
- Keep one `IntegrationTestContext` instance per integration specification, created in `beforeAll` and torn down in `afterAll`. In every `beforeEach`, the FIRST context operation MUST be `await ctx.createContext({ imports: [AppModule] })`; resolve the repository, publisher and all other production dependencies from `ctx.app` after that operation. The integration Jest project MUST initialize one controlled PostgreSQL container for the run and build one canonical template database by applying every production migration. Each context owns an isolated PostgreSQL database cloned from that verified template before every test and removes it during teardown. Database cleanup must cover the complete database, including tables, indexes, constraints, and schema objects; deleting only application rows is insufficient. The dedicated migration-runner integration specification MUST continue to verify the production migration path independently in a separate temporary database on the shared PostgreSQL server.
- Run integration persistence against controlled real backing services (for example, Testcontainers and a real database engine) instead of mocked repositories or persistent local services. Test data and state must not leak between tests. Use dynamic ports, observable readiness checks, and deterministic cleanup.
- Obtain the actual `IdGenerator` and `DatetimeProvider` from the production DI container. Set narrowly scoped `jest.spyOn(provider, 'next')` and `jest.spyOn(provider, 'now')` outputs in `beforeEach`, with explicit production-format Snowflake IDs and realistic UTC timestamps. Spies control outputs on real DI-resolved providers; they MUST NOT replace these providers or alter other behaviors. Restore the spies after each test.
- Treat the production DI context as the sole source of resolved application collaborators. Do not use `overrideProvider`, mock repositories, replace the publisher, or bypass production bootstrap for application integration tests. An isolated integration test of a specific transport adapter may use its own documented boundary-specific fixture, but is not a substitute for application integration coverage.

- Use real framework composition, persistence, and collaborators. Do not mock message publishers, HTTP clients, repositories, or other collaborators. Only narrowly scoped output-control spies on real DI-resolved `IdGenerator` and `DatetimeProvider` instances are permitted by default.

- Application emitter integration tests stop at the real `MessageOutboxPublisher#publish` boundary. Use a call-through spy and do not replace the publisher with a mock.

- Event-handler integration tests must exercise that flow through the real messaging path. Publish the complete input event through `MessageOutboxPublisher#publish` with its production routing key; never invoke the handler's `handle` method directly.

- Event-handler integration tests wait with `waitUntil` for the handler's observable application effect. Use a bounded timeout and never an unconditional delay.

- Assert a production message handler through its observable application effects. When it emits another message, verify the complete output message and routing key only through a call-through spy on the real publisher; do not add another test-only receiving handler.

- Use `requestFactory()` rather than raw supertest. Override tenant headers on the existing request with `.set('x-tenant-id', value)`.

- Import test infrastructure through `@test-lib/\\\*` and production code through `src/\\\*`. Tag integration suites with `[Integration]`.

- Use the repository’s canonical `loadAsJson()` and `loadResponseFixture()` file-contract helpers for request and response comparisons. Compare response bodies inside `soft.check` with `expect(actual.body).toEqual(loadResponseFixture(path))`; never pass `soft` or the response body to `loadResponseFixture()`. Store scenario-named request, response and error contracts under `test/resources/<module>/{request,response,response-error}/`. Assert complete JSON without masking controlled IDs, UTC timestamps, tenant IDs or other deterministic fields. No snapshots or partial-body assertions may substitute for a complete stable JSON contract.

- Seed state only through domain repository contracts. Never call an application service, command handler, or HTTP endpoint to prepare another SUT. Read persisted state back through the repository.

- Every controller suite implements the applicable baseline below. A scenario may be omitted only when the endpoint does not expose that behavior, not because another layer has a unit test for it.
