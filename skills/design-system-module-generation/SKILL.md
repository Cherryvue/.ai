---
name: design-system-module-generation
description: Generate a Design System module using public contracts.
---

# design-system-module-generation

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow `agent.md`, `project.md`, and `framework_contracts.md`.

Distinguish marker generation from the full entity scaffold. Use public components only; routes, data, API, authorization, and behavior remain application-owned.

1. Resolve the installed Design System package, version, export map, and generator contract. Prefer `cherryvue-ds contract show` when available; use installed public declarations for an older version.
2. Choose marker mode or the explicit `entity` scaffold from the user's requested outcome. Preview the generated files and stop on name, path, or target conflicts.
3. Generate the selected module once. Check imports against installed public exports; do not add application-owned routes or data behavior to a shared scaffold.
4. For a record list, use the matching packaged Storybook Application Pattern. Register the target route and capabilities in the browser fixture inventory and run `cherryvue-ds verify`.
5. Run the generated consumer's typecheck, tests, and package checks specified by the installed generator contract. Report the generated paths and any application work still required.
