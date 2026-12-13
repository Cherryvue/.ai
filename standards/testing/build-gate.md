## Build-check gate

- For an ordinary coherent code batch, run targeted lint, type checks, and tests after the source edits; do not run `pnpm build-check` merely because `src/` or `test/` changed.

- Treat every observed lint, TypeScript, or build error as work to resolve; do not claim a green gate from a targeted check.

- Do not suppress, ignore, downgrade, or defer an error merely to finish the cycle.

- At explicitly requested final acceptance or delivery, and before a backend pull request, `pnpm build-check` is mandatory alongside the other required gates.
- `build-check` performs build, lint, formatting, and other static checks; run tests as a separate gate.

- The plan names one owner for each final gate. Reuse a passing result only while
  its files, configuration, and relevant environment remain unchanged. Until
  those gates run and pass, report acceptance as pending.
