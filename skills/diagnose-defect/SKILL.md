---
name: diagnose-defect
description: Diagnose a defect, regression or unexpected behavior without making repairs.
---

# diagnose-defect

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow the governing `agent.md` and `project.md` if not already loaded. All paths below are relative to that root.

Read `debugging.md` and applicable technical standards. Reproduce, trace the causal chain, identify the violated invariant and report evidence, scope and smallest fix. Read `ops.md` for operational incidents.

For framework behavior, identify the exact public symbol or rule before proposing a cause.
