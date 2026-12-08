## Files, scope, and order

- Mirror `src/` under `test/`. A test file has the same stem as the source subject and uses `.spec.ts` for unit tests or `.integration-spec.ts` for integration tests.

- Every top-level `describe` in a test file must include `[Unit]` or `[Integration]` in its name according to the test type, for example `describe('createLoggerAdapter [Unit]', () => {`.

- Do not create empty test files/folders or mix unrelated subjects or test types. Prefer one public subject per file; test stable public contracts, not implementation internals. A controller integration specification verifies the complete externally observable HTTP contract; it MUST NOT be replaced with tests of services or handlers that merely reproduce its implementation. Do not test private methods, incidental interactions, internal call sequences, or framework/vendor behavior.

- Test order is mandatory, not stylistic. Within every file and every route `describe`, place all ordinary successful scenarios first, followed by additional valid variants, validation failures, missing resources, tenant-isolation failures, domain/conflict failures, technical failures, and finally edge/boundary cases.

- Never interleave a failing or edge scenario between happy-path tests. A successful HTTP status does not make a boundary scenario a happy path: empty collections, maximum page size, tenant isolation, duplicate keys in another tenant, unchanged unique values, and other boundary conditions remain at the end.

- The coverage lists below define what must be tested; this ordering rule defines where each test must appear.

- Names describe behavior with `when <condition> should/expect <outcome>`; avoid vague names and implementation details.

- Do not duplicate coverage. Every test proves a distinct behavior.
