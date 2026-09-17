# Testing

## load when

Tests or validation are planned, reviewed, changed, or run. Load the matching technical scope; load `ponytail.md` for code changes other than `.ai` policy edits.

## Convention

Follow the repository runner, naming, suffixes, structure, fixtures, helpers and mandatory commands. When no convention exists, use `*.spec.ts` for units and `*.integration-spec.ts` for integration. Do not create empty test files/directories or broad reusable test frameworks without a current need.

Name every test by condition and externally observable outcome: `when ... should ...`, `when ... expect ...`, or `should ...`. Avoid vague or implementation-only names.

Use visible build → operate → check groups with one blank line. Keep setup explicit, prefer one execution and one main behaviour per test, and assert complete externally observable contracts where known: payload, ordering, status/exit code, headers/metadata, events and durable side effects. Do not weaken an exact contract with partial matchers, optional access, `any`, unsafe casts or arbitrary assertions.

NF verification ends only with zero findings and zero suppressions. Test structure, typed identifiers, and source formatting remain subject to the canonical ESLint configuration.

## Test selection

- Unit tests isolate public domain rules, transformations, validation, parsers, mappers and focused services; use real values when cheap and narrow fakes only at genuine collaborators. Do not test private methods, framework/vendor internals or incidental call counts.
- Integration tests exercise controlled composition where wiring, persistence, transactions, serialization, authorization or an integration contract matters. Do not mock away the boundary being tested or duplicate unit coverage without additional value.
- Prioritize public contracts, trust boundaries, error mapping, persistence/rollback, authorization/scope isolation, idempotency, concurrency, messages/events and user-visible workflows. Coverage is confidence, not line percentage.
- Parser/mapping changes cover valid, invalid and boundary forms plus contractual normalisation/round trips. Persistence changes cover relevant values, ordering, uniqueness, nullability, pagination, rollback, scopes and conflicts.
- A bug regression test belongs at the public boundary that would have caught the broken contract, not merely the internal failing line.

## Determinism and isolation

Control clocks, IDs, random values, locale/timezone, network, storage, queues and external services. Do not depend on real endpoints, host state, fixed ports, arbitrary delays, mutable global/module registries, execution order, `--runInBand` or force-exit to hide leaks. Restore any unavoidable global mutation.

Synchronize async tests on observable completion (returned promise, event, message, durable state), not timeouts; a timeout may only bound a wait. For concurrent flows, prove the intended ordering/invariant and clean up every resource. Avoid shared mutable fixtures and test data collisions.

## Validation

Validate progressively: static/diff reasoning, focused affected check, module boundary/integration, then the broadest gate justified by blast radius or policy. Run mandatory repository gates verbatim. Do not repeatedly rerun expensive successful checks without a relevant change. Report commands actually run and environment-dependent gates not run.
