---
name: execute-plan
description: Execute an approved implementation plan without redesign or scope expansion.
---

# execute-plan

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow the governing `agent.md` and `project.md` if not already loaded. All paths below are relative to that root.

Read `plan_execution_rules.md`. Verify the handoff against current evidence, execute ordered steps, and stop if a material assumption fails. Apply matching standards and validation gates.

Recheck contract evidence when a relevant installed version or artifact has drifted.
For an affected durable step, recheck its prepared intent, transaction and observable-state assumptions; stop on material drift. Reuse unchanged evidence and select only applicable risk audits from `agent.md`.
