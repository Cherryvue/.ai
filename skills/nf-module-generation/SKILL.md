---
name: nf-module-generation
description: Create an NF module through a verified generator or authorized manual composition, according to installed capability.
---

# nf-module-generation

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow `agent.md`, `project.md`, and `framework_contracts.md`.

Confirm the exact installed NF artifact, public contract and generator capability before use. Current consolidated NF has no generator: if implementation is authorized, compose the requested module manually; if the request specifically requires generator execution, report unsupported capability. Never emulate a dry run or recreate templates. Run targeted checks after the batch and full gates at authorized acceptance or backend pre-PR validation.

1. Resolve artifact identity, requested module, owning specification and existing application pattern through `framework_contracts.md`. Query exact `module-layout`, `builder-model` and `effect-handler` recipes, plus only applicable HTTP, authorization, repository, transaction, messaging and composition recipes.
2. List exact authorized files and preserve application ownership of the Nest root, registration, identity, persistence, migrations, tests and deployment. Do not silently change protected state.
3. Compose current-NF modules manually, preserving lazy Effect execution, tenant scope and existing application composition. Review write stages and transaction semantics only where changed. HTTP integration tests use real application boundaries, not an invented NF bootstrap helper.
4. An older installed artifact may use a documented public generator only after exact capability and dry-run verification; stop on conflicts and never use force without authority. Run focused checks after the coherent batch, then required full gates at authorized acceptance or backend pre-PR validation. Report paths, keys and results.
