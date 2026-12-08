## Build-check gate

- After every completed code-generation or code-editing cycle that changes files in `src/` or `test/`, run `pnpm build-check`. Do not run it when no files in `src/` or `test/` changed.

- Treat every reported lint, TypeScript, or build error as part of the current cycle: fix it and rerun `pnpm build-check` until it exits successfully.

- Do not suppress, ignore, downgrade, or defer an error merely to finish the cycle.

- When files in `src/` or `test/` changed, `pnpm build-check` is mandatory in addition to the targeted tests; it does not authorize or replace a full test suite.

- The plan names one owner for each final gate. Reuse a passing result only while
  its files, configuration, and relevant environment remain unchanged.
