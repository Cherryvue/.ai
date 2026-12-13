## Test execution scope

- Prefer one named test function when one behavior changed: `npx jest <test-file> --testNamePattern="<test name>"`.

- Use `npx jest <test-file>` when the change affects several cases in one file.

- Use a module-scoped path or pattern only when the change spans multiple test files in that module.

- Never run repository-wide tests, a full unit or integration suite, coverage, bare `jest`, `npm test`, `pnpm test`, or another broad test command unless the task, governing repository instructions, or approved validation plan requires it. Communicate the exact scope before running it.

- A successful narrow test does not authorize expanding the test scope. Communicate the exact scope before a full suite; do not request repeat approval when the governing instructions, approved plan, or explicit task requires that gate.

- Run one coherent edit cycle and targeted proof at its boundary. Run the required composite script under one named final-gate owner only at explicitly requested final acceptance or delivery, or before a backend pull request. A composite script keeps its own real runner semantics; report its exact command and result rather than treating it as authorization for unrelated suites.

- Keep focused and final lists free of equivalent commands across owners.
  Reuse evidence while the files, configuration, and relevant environment
  remain unchanged. After a meaningful correction, rerun affected checks
  according to their owner's requirements.
- Retain complete logs locally and share the failed command and relevant
  output for correction. Record exact commands, results, and any gate still
  pending.
