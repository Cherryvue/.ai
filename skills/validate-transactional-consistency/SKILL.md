---
name: validate-transactional-consistency
description: Audit durable state changes, transaction participation, concurrency, retries, idempotency and asynchronous delivery.
---

# validate-transactional-consistency

Resolve the package root two levels above this skill directory, following symlinks. Load `agent.md` and `project.md` if needed. Read `review.md`, `backend_arch.md`, `testing.md`, `standards/backend/persistence.md` and `standards/backend/boundary-discipline.md`.

Identify the durable invariant and competing operations. Follow actual transaction/session and lazy Effect evaluation, scoped conditions, rollback, outbox/inbox, publish/ack timing, duplicate delivery, retry, lease, expiry and crash recovery. Require a credible interleaving or missing guarantee, not a generic race. Name the smallest corrective boundary and a test that would prove it.

Report evidenced findings in the `review.md` format, plus scope and residual limits. Audit mode is read-only; an approved implementer may correct in-scope findings without delegation.
