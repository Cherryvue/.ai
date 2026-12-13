---
name: plan-task
description: Create or revise a read-only implementation plan for medium or risky work, or an explicitly requested plan.
---

# plan-task

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow the governing `agent.md` and `project.md` if not already loaded. All paths below are relative to that root.

Read `plan.md` from the package root. Classify using `agent.md`, inspect only necessary evidence, and produce the prescribed plan and status marker. Do not implement.

For framework work, record the installed package version and exact public-contract keys; use the contract-first procedure in `framework_contracts.md`.
For durable writes, record real acquisition/write stages, prepared fields, first store call, transaction and failure evidence. Select only the matching risk audit from `agent.md`.

Where the governing workflow requires a separate planning role, return exact
evidence references and separately owned focused and final checks in the
handoff. In direct execution, reuse the same plan after the read-only planning
step. The skill itself never starts another role.
