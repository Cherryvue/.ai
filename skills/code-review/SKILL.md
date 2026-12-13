---
name: code-review
description: Review a requested diff for evidence-backed correctness, security, architecture or operational defects.
---

# code-review

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow the governing `agent.md` and `project.md` if not already loaded. All paths below are relative to that root.

Read `review.md` and applicable technical standards. Trace reachable triggers and affected consumers. Report findings by severity with concrete evidence and minimal correction; do not patch unless asked.

For framework findings, cite the exact installed public symbol or rule from `framework_contracts.md`.
Select only matching audit procedures from `agent.md`; keep audit read-only and avoid repeating a deterministic lint diagnostic.
