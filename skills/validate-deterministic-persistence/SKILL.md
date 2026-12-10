---
name: validate-deterministic-persistence
description: Audit prepared write intent, deterministic values, persistence purity and independent state expectations.
---

# validate-deterministic-persistence

Resolve the package root two levels above this skill directory, following symlinks. Load `agent.md` and `project.md` if needed. Read `review.md`, `backend_arch.md`, `testing.md`, `standards/backend/persistence.md`, `standards/backend/contracts.md`, `standards/backend/boundary-discipline.md`, `standards/testing/determinism.md` and `standards/testing/assertions.md`.

Audit the requested mutation or diff; absent a target, inspect local changes and report missing scope if none exist. Trace ingress, handler, converter, repository service, entity repository, schema defaults or hooks, and tests. Identify each genuine acquisition and write stage and its first store call. List intended fields, conditions and value sources. Follow executed Effect paths, branches, retry and bulk/upsert behavior. Compare expectations with independent inputs rather than observed output.

Report only evidenced violations with path/line, first call, undecided value and minimal correction. Use the severity, confidence, trigger and impact format in `review.md`; state audited scope and semantic limits. Audit mode is read-only. During approved implementation, return in-scope findings to the same implementer.
