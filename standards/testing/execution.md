## Test execution scope

- Prefer one named test function when one behavior changed: `npx jest <test-file> --testNamePattern="<test name>"`.

- Use `npx jest <test-file>` when the change affects several cases in one file.

- Use a module-scoped path or pattern only when the change spans multiple test files in that module.

- Never run repository-wide tests, a full unit or integration suite, coverage, bare `jest`, `npm test`, `pnpm test`, or another broad test command unless its exact scope has first been clearly communicated and the user explicitly requests or approves it, including through an approved plan or explicit task scope.

- A successful narrow test does not authorize expanding the test scope. Communicate the exact scope before a full suite; do not request repeat approval when the approved plan or explicit task already requires that gate.

- Run one coherent edit cycle and targeted proof at its boundary. Run the required composite script under one named final-gate owner only at explicitly requested final acceptance or delivery, or before a backend pull request. A composite script keeps its own real runner semantics; report its exact command and result rather than treating it as authorization for unrelated suites.
