---
name: write-unit-tests
description: Create or update unit tests, including converter tests, using project testing conventions.
---

# write-unit-tests

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow the governing `agent.md` and `project.md` if not already loaded. All paths below are relative to that root.

Read the testing index and mandatory common sections, then `standards/testing/unit.md`. Apply relevant technical standards. Cover distinct public behaviors with deterministic complete expectations; run focused validation.

Use the installed framework's intended helper or public contract, never a lookalike test double.
For converter tests, prepare complete expectations from controlled inputs and providers before invoking the converter; do not use its output to define expected values.
