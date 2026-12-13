# Testing Requirements

These rules apply to every unit and integration test. Tests are short, readable, deterministic, isolated, behavior-focused, and aligned with source structure.

Read only applicable sections in full. Common rules and relevant validation gates are mandatory; consult every relevant specialized section.

- Files, scope, and order: `standards/testing/layout.md`
- Test body: `standards/testing/body.md`
- Helpers and data: `standards/testing/fixtures.md`
- Assertions: `standards/testing/assertions.md`
- Unit tests: `standards/testing/unit.md`
- Integration tests: `standards/testing/integration.md`
- Required controller integration coverage: `standards/testing/http-coverage.md`
- Implementing controller integration tests: `standards/testing/http-implementation.md`
- Determinism and cleanup: `standards/testing/determinism.md`
- Grouping and coverage: `standards/testing/coverage.md`
- Test execution scope: `standards/testing/execution.md`
- Build-check gate: `standards/testing/build-gate.md`
- NF architecture, lint, and quality gate: `standards/testing/nf-gate.md`

The plan names separate owners for focused checks and final gates. Under the
strict wrapper, the implementer runs focused checks and the declared final-gate owner
runs exact contract commands from the final list. Run mandatory broader checks
within their authorized scope and do not request repeat approval for those
gates. See `standards/testing/execution.md` for how to reuse check results and
handle failures.
