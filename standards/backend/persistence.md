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

Atomic write boundaries MUST use `@Transactional(Connection.name)` imported from
`@nestjs-cls/transactional`, using the registered named connection that owns the
write. The decorator, all participating EntityRepositories and outbox operations
MUST resolve that same CLS transaction host. Do not use the default host or delegate
to `UnitOfWork`. Preserve the optional `UnitOfWork` compatibility API only where the
installed contract still exposes it.

Every persistence project MUST maintain one canonical Mermaid `erDiagram` of
physical models and relationships, updating it whenever a table or foreign key
changes. Every direct `src/<module>` directory MUST have a `README.md` covering
responsibility, model and relationships, key decisions, business rules,
persistence, events, endpoints (or their absence), dependencies, and the
source-of-truth specification.

Keep durable truth in the project-authoritative store. Scope every read and write by the applicable authenticated identity and ownership boundary. Use constraints, transactions, atomic claims, locks, or conditional writes as the narrowest correct concurrency mechanism; a process-local lock is not distributed correctness. Commit related mutation, audit, and publishable state atomically or leave an explicit recoverable state. Do not create, generate, run, or hand-edit a migration without authorization; make approved migrations forward-deployable and compatible with the required rollout.

For each write stage, determine complete write intent before its first repository or store operation, once required input is available. A prior stage may acquire genuinely required stored or external data. A stage boundary must follow a real input dependency or business decision; validation-only reads may accept or reject prepared intent but must not choose its persisted values. Intent determines identity, scope, assigned business fields, application-owned IDs and timestamps, defaults, normalization, derived values and conditional update values. A partial update determines every changed field and its value; untouched fields may remain unknown. An atomic database operator is valid when intent supplies its exact effect and conditions. A deletion determines its target, scope and conditions.

Generate application-owned IDs and persisted timestamps through the applicable deterministic NF provider and owning converter, or use an explicit operation value when the contract permits it. Persistence adapters may translate representations, enforce atomic conditions and return outcomes; they must not choose business values, mutate input or introduce application-owned defaults, IDs or timestamps. Document genuinely technical storage-generated metadata separately. A retry of the same logical attempt preserves prepared intent and operation identity unless the contract explicitly requires recomputation from fresh input. Preparation must not move Effect execution outside its transaction.

For asynchronous work, validate versioned envelopes before persistence or domain use. Use inbox only when a side effect requires durable deduplication; prefer a natural key, constraint, conditional write, or state comparison when it directly makes the operation idempotent. Handle duplicate delivery before side effects, retain observable terminal failure, and define ownership, bounds, backoff, and classification for retries. Publish only facts made durable, and retain enough outbox or equivalent state to diagnose delivery. Idempotent commands use a scoped request identity and reject conflicting reuse. Cancellation, expiry, lease loss, and crash recovery cannot publish late success.
