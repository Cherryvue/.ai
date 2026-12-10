## Required controller integration coverage

### Every controller route

- Happy path: assert the exact success status, required headers, and complete response payload.

- Tenant boundary: use the same resource identity from another tenant. By-ID and mutation routes return 404; list routes return an empty page; the test must prove no foreign state was exposed or changed.

- Invalid path input: every SnowflakeId path parameter has a non-SnowflakeId case returning 400 with the complete error payload.

- Failure contract: every expected 400, 404, or 409 asserts both status and complete error payload. A mutation failure also reads the repository and proves state is unchanged.

- Side effects: successful mutations read through the repository and compare the complete persisted domain object. When two records exist, prove only the target changed. Every message emitted by the route must be captured through the real messaging integration and compared as a complete message according to the assertion requirements above.
- Prepare the complete expected persisted object independently before the request. After a rejected mutation, compare every affected record with its complete original state; for multi-record operations verify both changed and unchanged records.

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
