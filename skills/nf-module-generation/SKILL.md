---
name: nf-module-generation
description: Generate an NF module from the installed framework contract.
---

# nf-module-generation

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow `agent.md`, `project.md`, and `framework_contracts.md`.

Confirm the installed NF version and generator capability before use. Preview the exact files, stop on conflicts, and never use force without authorization. Run targeted generated-code checks after the batch; reserve full project gates for explicitly requested final acceptance or delivery and backend pre-PR validation.

1. Read the exact installed generator entry with `nf contract show` when supported. On an older version, inspect the installed `nf --help` and public generator documentation. Record the version and artifact origin.
2. Resolve the project root and module name from the request. Run the installed generator's dry run and review every proposed file and configuration edit. Stop if a target exists or an input contract is missing; do not infer module wiring.
3. Generate only the requested capability. Treat an operation skeleton as unconnected until the application owner implements behavior and registration.
4. Run focused generated-code checks at the batch boundary. At explicitly requested final acceptance or delivery, and before a backend pull request, run the project's required build, tests, and canonical `nf verify` with zero findings and suppressions. Record generated files and the exact installed contract key.
