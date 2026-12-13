<!-- cspell:words Liquibase reslover -->

# Backend work

## load when

Backend code, contracts, persistence, events, runtime work, or backend tests are involved.

## load with

Load the matching task scope and `testing.md` for a change; use `plan.md` before an unassigned mutation.

## rules

### Naming

Authored backend source, tests, scripts, and paths MUST NOT contain the case-insensitive typo `reslover`, including within longer names. Generated output, dependency/vendor names, and required tool configuration keys are exempt.

Authored backend method names MUST NOT end in `ByTenant`; accept tenant parameters explicitly and use names such as `findAllBy` when appropriate.

### Source layout

Prefer generating new backend modules with `nf-cli`, then edit the generated code to meet the project requirements.

Backend changes MUST use `nf-mcp` to discover and verify applicable `@cherryvue/nf-*` APIs before local implementation. A confirmed reusable NF gap MUST be implemented under `src/common-lib/<area>/domain` or `src/common-lib/<area>/adapter`, never copied into a feature; promote it to NF only after sufficient stable cross-feature reuse.

Imports form one contiguous block at the start of a source file and MUST be followed by exactly one blank line before the first declaration. Class constructors and methods MUST be separated by one blank line, as must consecutive methods. When a declaration has two or more decorators, every decorator MUST be on its own line directly above that declaration; inline decorator sequences are forbidden.

Author-owned backend names and paths MUST NOT contain resolve or resolver, except required third-party assertion APIs. Imports form one block followed by one blank line; class methods and decorators use separate lines.

### Boundaries and composition

Trace the real path from ingress through validation, application behavior, domain rules, ports, adapters, persistence or integration, and response. Follow the established module layout and dependency direction. Keep domain and application behavior independent of transport, framework, storage, environment, and concrete integration details. Adapters own those details and implement explicit ports where a real boundary or multiple implementation exists. Composition roots wire dependencies; controllers, handlers, routes, and modules do not absorb business policy. Reuse established contracts; promote code only after stable cross-feature reuse. Do not introduce interface-per-class or a universal file layout.

Controllers are transport adapters only: they MUST convert validated transport data, invoke one matching handler, and map its result. Controllers MUST NOT throw exceptions, make business decisions, branch on domain outcomes, perform retries, or own authorization/persistence policy. Handlers and domain/application code own those decisions and stable failure mapping.

### Models, contracts, and failures

Every class that represents durable or internal application data MUST extend
`BuilderModel`, or an approved NF base class that already extends it, such as
`MessageBase`. This includes domain models, persistence entities, commands,
queries, events, responses, list items, and filters. Request DTOs are the
transport exception: they are ordinary validated classes and MUST NOT extend
`BuilderModel`, expose builders, or be represented as
`Omit<Request, 'toBuilder'>`. `FilterableFields` and `SortableFields` remain the
specialized filter and sort bases.

Operation `*Parameters` and composite `*ResponseData` contracts MUST be
`BuilderModel` classes and callers MUST construct them with
`Contract.builder()...build()`, never object literals. A controller MUST pass
the complete transport and identity context to its converter and MUST NOT patch
the converted result with `toBuilder()`.

Model-to-persistence-entity converters MUST construct their target with
`TargetEntity.builder()...build()`; `Builder(TargetEntity)` is forbidden.

Keep request, command/query, domain, persistence, event, and response models distinct when their responsibilities differ. Map fields deliberately; do not use unchecked casts, accidental spread mapping, or implicit identity/scope propagation. Make filters, ordering, pagination, nullability, ownership, version, and lifecycle state explicit. Validate every untrusted route value, header, claim, message, callback, persisted document, and environment-derived value before use. Preserve missing versus null semantics where contractual.

Expected failures have stable, safe error codes and mappings. Never turn validation, authorization, or technical failure into a success default or swallow causal evidence. Public diagnostics exclude credentials, tokens, raw sensitive content, internal stacks, and data outside the caller's scope. Authorize existence-sensitive queries before disclosure; verify ownership, state, and expected version before mutation.

Repository query models MUST be classes extending `BuilderModel` in `core/domain/<module>.query.ts`. Repository interfaces MUST live in `core/domain/<module>.repository.ts`, explicitly declare every available method, and never extend a base repository interface. Repository services MUST be imported directly from `<module>-repository.service.ts`; adapter `<module>.repository.ts` files that only re-export a repository service are forbidden. The service implements the domain repository interface. Tables use plural physical names. Inject repository dependencies by their SCREAMING_SNAKE_CASE Symbol token and concrete dependencies by their class token.

The repository query is the only list query. A
`QueryRequestTo<Module>QueryConverter` maps the parsed HTTP request directly to
that query, and `<Module>QueryHandler.handle(<Module>Query)` passes it to the
repository. Redundant `List*Query` wrappers and repository `findAllByQuery`
overrides that only delegate to the base implementation are forbidden.
`QueryRequest.pagination` is the normalized cursor/page union from
`@cherryvue/nf-contracts` and converters pass it through directly; they do not
reconstruct either variant.

Every response DTO extends `BuilderModel`. Every command handler emits one matching past-tense action event after successful persistence, and a variable holding a built `*Event` ends in `Event`. Every POST that creates a resource uses `@SetLocation('/resources/:id')`. Public routes use `@AllowPublicAccess()`. `@UseOutbox()` establishes the transactional outbox boundary in which `@OutboxPublisher()` persists messages. Behavior decorators use imperative names; `@WithPermission()`, `@OnMessage()`, and `@OnMessageInbox()` are the explicit established exceptions. Every exception supplies a descriptive SCREAMING_SNAKE_CASE `code`.

`@QueryRequest({ filterClass, sortClass })` owns filtering and sorting parsing;
controllers do not pass parser callbacks. Either class may be omitted when the
endpoint does not support that part of the query contract. Pagination and
response headers retain their existing HTTP representation.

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

### Integrations, security, and compatibility

External services receive only permitted context and have explicit timeouts, retry bounds, health or fallback policy, safe diagnostics, and terminal outcomes. Fallback never weakens capability, authorization, or output constraints. Validate management configuration at creation or publication as well as at execution. Use immutable versions or snapshots where reproducibility matters; terminal states do not regress.

Use least authority, secret references, allowlists, redaction, retention, and audit records appropriate to the project. Observability records lifecycle, latency, error class, retry or fallback, queue health, validation failure, and cost or quota with safe labels. Before changing a public route, message, schema, table, or published format, identify producers, consumers, compatibility direction, rollout sequence, and partial-deployment recovery. Prefer additive evolution and tolerant readers until removal is verified.

### Detailed boundary discipline

Parsing and validation happen before business use even when a transport or framework claims a value is typed. Reject malformed identity, date, cursor, enumeration, pagination, signature, scope, and version fields with a stable public result. Keep authenticated scope explicit throughout application and repository calls; never infer an authorization boundary from an unscoped identifier. Validate configuration and persisted flexible documents against their declared policy before they influence execution.

Repository adapters translate storage representations into domain models
without leaking driver objects. They MUST NOT manufacture application resource
exceptions. Expected absence from `update` and `deleteById` is represented by
`Option` and mapped by the handler; technical persistence failures propagate to
the global exception filter as HTTP 500. Do not preflight deletion with
`exists()`: use one atomic `deleteById`. Use summaries or read models for list
contracts rather than loading full state without need. Ensure filtering,
ordering, and cursors are deterministic. A transaction contains every durable
change a retry could otherwise observe halfway through. Workers claim work
atomically, persist attempt or lease state when needed, and recover safely after
interruption.

Repository methods that return one record which may be absent MUST return `Promise<Option<T>>` from `fp-ts/Option`; adapters return `O.some` or `O.none` and callers handle both cases explicitly. Empty collections remain collections, and nullable fields or optional arguments do not become `Option` without an absent-record boundary.

Repository `update` returns `Promise<Option<Model>>`; `deleteById` and
`exists` return `Promise<Option<string>>`. `exists` selects the persisted ID;
callers consume it with `pipe` and `throwIfNone`/`fold`, never boolean coercion,
or direct `.value` access. When absence is an error, callers MUST map it inside
`pipe`; when the target contract is genuinely optional or nullable, callers
MUST use `O.toUndefined` or `O.toNullable` rather than inspect the `Option`.

Every enum belongs in a file containing only that enum and imports. Exported
decorator factories and authorization manifests have JSDoc explaining purpose
and behavior. Permission codes are exported `PERMISSION_*` constants and every
`WithPermission` uses a constant, not a literal. Do not create pass-through
wrappers around imported functions or decorators.

Every expected exception has an explicit SCREAMING_SNAKE_CASE code and retains
its cause. Persistence adapters translate driver failures, including PostgreSQL
unique violations, into public persistence errors; handlers map those errors to
the stable domain-facing code when required. Direct exceptions MUST be
constructed and thrown at the decision site; named functions whose only effect
is throwing an exception are forbidden. A scoped existence pre-check SHOULD
make an expected unique conflict explicit before the write, but the database
constraint and its stable `UniqueConstraintViolationError` mapping MUST remain
authoritative for concurrent writes. Models in handlers and repository services
are created by dedicated converters, and nested transformations passed to
builders are first assigned to a named intermediate value.

Every `if`, `else`, loop, and other control-flow body MUST use braces, including
single-statement bodies.

An optional single repository record is Promise<Option<T>>; collections and nullable fields remain their native collection/null contracts. pgTable declarations belong in src/<module>/core/adapter/<table>.table.ts. In Drizzle converters, `typeof TABLE.$inferSelect` is the concise row alias and `InferSelectModel<typeof TABLE>` is the equivalent form used by an `implements` clause; choose the form required by the TypeScript position without introducing a second contract. Repositories only query and map storage records; handlers own absence mapping, defaults, lifecycle, and access policy.

For queues and messages, preserve envelope identity and causal metadata across retry or dead-letter handling. Additive version evolution is the default; removal waits for consumer migration. Retry classification distinguishes transient dependency trouble from validation or domain rejection. Terminal failure has an observable code and sanitized diagnostic. Never emit a claim before the durable change that makes it true has committed.

For provider, tool, or sandbox integration, enforce allowed capabilities and explicit input and output contracts. Invalid output, exhausted fallback, cancellation, expiry, and unavailable dependency each resolve to their defined terminal outcome. Retain trace, quota, or cost evidence only at the authorized scope and with redaction. Do not record raw authorization, credentials, prompts, artifacts, or third-party content by default.

## done

The change preserves inward boundaries, scoped durable correctness, compatibility, and safe observed failures.
