### Durable correctness

Reusable code MAY move to `src/common-lib/<area>/domain` or
`src/common-lib/<area>/adapter` only after at least two real consumers are
confirmed. Do not promote a one-consumer helper.

PostgreSQL migrations MUST use Liquibase with the Groovy DSL and consist of
small, numbered changesets with immutable forward and rollback operations.
Liquibase MUST execute each changeset in a transaction, prevent concurrent
runners, and retain ordered history with checksums. It MUST reject changed,
missing, duplicate, or out-of-order applied changesets. Alternative migration
runners and TypeScript migrations or SQL scripts executed outside Liquibase are
forbidden. Migration changes require real PostgreSQL integration coverage for
forward execution, rollback, checksum validation, history, and concurrent
runners.

Atomic write boundaries MUST use parameterless `@Transactional()` imported from
`@nestjs-cls/transactional`. It MUST be backed by CLS and MUST NOT delegate to
`UnitOfWork`; `UnitOfWork` remains an optional compatibility API.

Every persistence project MUST maintain one canonical Mermaid `erDiagram` of
physical models and relationships, updating it whenever a table or foreign key
changes. Every direct `src/<module>` directory MUST have a `README.md` covering
responsibility, model and relationships, key decisions, business rules,
persistence, events, endpoints (or their absence), dependencies, and the
source-of-truth specification.

Keep durable truth in the project-authoritative store. Scope every read and write by the applicable authenticated identity and ownership boundary. Use constraints, transactions, atomic claims, locks, or conditional writes as the narrowest correct concurrency mechanism; a process-local lock is not distributed correctness. Commit related mutation, audit, and publishable state atomically or leave an explicit recoverable state. Do not create, generate, run, or hand-edit a migration without authorization; make approved migrations forward-deployable and compatible with the required rollout.

For asynchronous work, validate versioned envelopes before persistence or domain use. Use inbox only when a side effect requires durable deduplication; prefer a natural key, constraint, conditional write, or state comparison when it directly makes the operation idempotent. Handle duplicate delivery before side effects, retain observable terminal failure, and define ownership, bounds, backoff, and classification for retries. Publish only facts made durable, and retain enough outbox or equivalent state to diagnose delivery. Idempotent commands use a scoped request identity and reject conflicting reuse. Cancellation, expiry, lease loss, and crash recovery cannot publish late success.
