---
name: write-integration-tests
description: Create or update integration tests for HTTP, persistence, messaging or other real application boundaries.
---

# write-integration-tests

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow the governing `agent.md` and `project.md` if not already loaded. All paths below are relative to that root.

Read the testing index and mandatory common sections, then `standards/testing/integration.md`. For HTTP read both HTTP sections. Preserve production composition, security and deterministic isolation; apply relevant technical standards and validation gates.

Use real framework composition and contract-confirmed helpers for integration boundaries.
For mutations, prepare independent expected state, read back full persisted objects, and prove failure leaves affected and unaffected records unchanged. Verify rollback and side effects at the real boundary when applicable.
