## Implementing controller integration tests

- Create one integration spec per controller and group scenarios by route. Order `it` blocks strictly as: ordinary happy path → other normal valid variants → validation/400 → missing dependency or target/404 → tenant isolation → domain conflict/409 → technical failure → edge and boundary cases. Finish every earlier group before starting the next, including inside nested `describe` blocks and `it.each` tables.

- In `beforeAll`, create exactly one `IntegrationTestContext`. In every `beforeEach`, first call `await ctx.createContext({ imports: [AppModule] })` to replace the context's isolated PostgreSQL database with a fresh clone of the canonical migrated template database, then resolve real repositories and deterministic DI providers from `ctx.app`, configure narrow ID/time spies, and create the tenant-scoped request factory. Restore spies in `afterEach` and tear down the context in `afterAll`.

- Build `expected` before seed data. Seed the minimum state directly through repositories. Use a named helper for every alternate tenant, ID, state, unique key, timestamp, or business status.

- Load requests, expected HTTP responses and errors from exact, descriptive JSON fixtures under `test/resources/<module>/{request,response,response-error}/`. Never normalize controlled IDs or timestamps. Reuse an error fixture only when the public error contract is intentionally identical.

- Execute the HTTP request and any immediate repository read-back in the single execute group. Convert repository `Option` values explicitly before assertion.

- Wrap status, headers, payload, and persistence checks in one `softly` block. Compare complete values; do not replace persistence verification with response-only assertions.

- For every failed mutation, capture the complete pre-existing expected object before execution and compare it with repository state afterward. Also verify absence of a newly created record where applicable.

- Use `it.each` only for simple filter, sort, or validation variants. Give each row a behavior-revealing case name and keep expected fixture, status, query/payload, and expected headers explicit.
