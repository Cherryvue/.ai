## Assertions

- Store the value under test in `const actual` before asserting. Store every structural expectation in `const expected` during prepare; never build it inline inside `toEqual`, except for response fixtures loaded with `loadResponseFixture()`.

- Use `toEqual` for values, including objects, arrays, domain values, and DTOs. `toBe` is allowed only with a string, number, bigint, boolean, `null`, `undefined`, or interpolation-free template literal. Assert exact constructor identity with `toHaveProperty('constructor', ExpectedClass)`.

- Construct typed expected models and events with builders, not raw complete object literals.

- Assert published messages on `publisher.publish` itself, never on a detached `jest.spyOn(..., 'publish')` handle.

- Resolve Supertest `Test` values through their Promise API before awaiting; never await a known non-Thenable value.

- Every positive mock-call argument assertion uses `toHaveBeenNthCalledWith` with an explicit one-based call position. Never use `toHaveBeenCalledWith`, and never pair `toHaveBeenNthCalledWith` with a separate `toHaveBeenCalledTimes`; use `toHaveBeenCalledTimes` only when the call count itself is the contract and the arguments are intentionally irrelevant.

- Compare full ordered arrays and full response payloads. For integration contracts, store exact, scenario-named JSON files under `test/resources/<module>/{request,response,response-error}/`; load request fixtures and assert response/error bodies with the repository’s canonical file-contract utilities. Assert every controlled Snowflake ID, timestamp, and other deterministic value exactly; NEVER normalize, strip, mask, or replace these fields before comparison. Do not inspect individual elements/fields, use partial matchers, optional chaining, or snapshots when an explicit full expectation is practical.

- Assert observable public behavior: returned values, errors, state, events, persistence, transactions, authorization, tenant isolation, and visible side effects. Prefer boundary integration tests where they prove real collaboration; use unit tests for converters and genuinely complex behavior not already verified at the public boundary. Do not assert private steps, framework behavior, irrelevant calls, or exact call counts unless the contract requires them.

- For a mutation, read back through the public repository and compare the complete resulting object with an independently prepared expectation. On failure, prove complete state is unchanged; for multi-record operations, prove both affected and unaffected records. Do not normalize away controlled fields.

- Every application behavior that emits a message must use a call-through spy on the real `MessageOutboxPublisher#publish` and compare the complete emitted message plus its routing key at its explicit call position. Do not assert the call count separately and do not add a test-only receiving handler to verify delivery; transport delivery is owned by the messaging dependency.

- For HTTP/RPC/CLI/message responses, capture the response, assert status/metadata separately, then compare the complete payload. Create endpoints verify `Location`; list endpoints verify `x-total-count`, `x-per-page`, and `cache-control: no-cache`, and by-ID reads verify `cache-control: no-cache`.
