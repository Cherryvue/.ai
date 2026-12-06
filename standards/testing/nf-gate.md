## NF architecture, lint, and quality gate

- All source and test files MUST comply with the repository's canonical NF architecture rules, ESLint configuration, formatting, and TypeScript checks. Test presets may exempt `typed-identifier-name` where the canonical NF configuration expressly permits it; do not add ad-hoc suppressions in test files.
- NF verification is complete only with **zero findings and zero suppressions**. Do not add `eslint-disable`, TypeScript error suppressions, NF suppressions, exclusions, weakened lint rules, or skipped checks to obtain a green result. Fix the underlying source or test violation instead.
- Run the repository's mandatory NF and build gates verbatim for the changed scope. In particular, when `src/` or `test/` changes, `pnpm build-check` remains mandatory after the edit cycle, alongside focused relevant tests. A green targeted test is not a substitute for passing the NF gates.
- Report the exact commands actually executed, whether each gate passed, and any environment-dependent gate not executed. Never claim compliance based solely on an unexecuted checklist.
