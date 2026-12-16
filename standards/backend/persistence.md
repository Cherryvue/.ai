### Durable correctness

#### Repository-only database access

Every application and fixture database operation MUST go through the owning
Repository and EntityRepository. The domain Repository defines the
application-facing persistence operations. Its implementation delegates database
work to the EntityRepository, which owns query execution and uses the named
transaction host designated for a named connection. Controllers, handlers,
jobs, gateways, responsibility adapters and test fixtures MUST call the
Repository boundary for reads, mutations, locks, outbox persistence and
specialized queries. This includes fixture setup and persisted-state readback.

Define specialized SQL inside EntityRepository operations. A permission
creation adapter such as `drizzle-permission-creator.ts` MUST call the
permission Repository and leave insertion and execution to the permission
EntityRepository. Shared SQL helpers may construct expression fragments for an
EntityRepository with no query execution. Apply the same boundary to native
repositories, custom join and locking semantics, and transactional outbox writes.
Liquibase retains ownership of schema migrations and their history.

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
`UnitOfWork`.

Every persistence project MUST maintain one canonical Mermaid `erDiagram` of
physical models and relationships, updating it whenever a table or foreign key
changes. Every direct `src/<module>` directory MUST have a `README.md` covering
responsibility, model and relationships, key decisions, business rules,
persistence, events, endpoints (or their absence), dependencies, and the
source-of-truth specification.

Keep durable truth in the project-authoritative store. Scope every read and write by the applicable authenticated identity and ownership boundary. Use constraints, transactions, atomic claims, locks, or conditional writes as the narrowest correct concurrency mechanism; a process-local lock is not distributed correctness. Commit related mutation, audit, and publishable state atomically or leave an explicit recoverable state. Do not create, generate, run, or hand-edit a migration without authorization; make approved migrations forward-deployable and compatible with the required rollout.

For asynchronous work, validate versioned envelopes before persistence or domain use. Use inbox only when a side effect requires durable deduplication; prefer a natural key, constraint, conditional write, or state comparison when it directly makes the operation idempotent. Handle duplicate delivery before side effects, retain observable terminal failure, and define ownership, bounds, backoff, and classification for retries. Publish only facts made durable, and retain enough outbox or equivalent state to diagnose delivery. Idempotent commands use a scoped request identity and reject conflicting reuse. Cancellation, expiry, lease loss, and crash recovery cannot publish late success.
