## Test execution scope

- Prefer one named test function when one behavior changed: `npx jest <test-file> --testNamePattern="<test name>"`.

- Use `npx jest <test-file>` when the change affects several cases in one file.

- Use a module-scoped path or pattern only when the change spans multiple test files in that module.

- Never run repository-wide tests, a full unit or integration suite, coverage, bare `jest`, `npm test`, `pnpm test`, or another broad test command unless its exact scope has first been clearly communicated and the user explicitly requests or approves it.

- A successful narrow test does not authorize expanding the test scope. Communicate and obtain explicit approval before running a full suite.
