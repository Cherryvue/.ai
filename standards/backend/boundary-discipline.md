### Detailed boundary discipline

Parsing and validation happen before business use even when a transport or framework claims a value is typed. Reject malformed identity, date, cursor, enumeration, pagination, signature, scope, and version fields with a stable public result. Keep authenticated scope explicit throughout application and repository calls; never infer an authorization boundary from an unscoped identifier. Validate configuration and persisted flexible documents against their declared policy before they influence execution.

Database operations follow [repository-only database access](persistence.md#repository-only-database-access), including in test fixtures.

Repository adapters translate storage representations into domain models, and translate driver failures including PostgreSQL unique violations into public persistence errors, without leaking driver objects. They MUST NOT manufacture application resource exceptions. Expected absence from `update` and `deleteById` is carried by `Option` and mapped by the handler; a handler maps a public persistence error to the stable domain-facing code when one is required; and a technical persistence failure propagates to the global exception filter as HTTP 500. Do not preflight deletion with `exists()`; use one atomic `deleteById`. Use summaries or read models for list contracts rather than loading full state without need. Ensure filtering, ordering, and cursors are deterministic. A transaction contains every durable change a retry could otherwise observe halfway through. Workers claim work atomically, persist attempt or lease state when needed, and recover safely after interruption.

Repository and read-only search operations return data or explicit absence/outcome. They must not mutate durable business state, orchestrate business processes, publish business events, invoke business validators, or manufacture expected application resource exceptions, including through statically resolvable local dependencies. Application consumers own expected validation and error mapping. Technical failures may propagate through the declared Effect error channel or documented persistence mapping; technical read instrumentation remains permitted.

Under current NF contracts, repository methods that return one record which may be absent MUST return `Effect<Option<T>, Error>` using Effect's `Option`; adapters return `Option.some` or `Option.none` and callers handle both cases explicitly. Empty collections remain collections, and nullable fields or optional arguments do not become `Option` without an absent-record boundary.

Repository `update` returns `Effect<Option<Model>, Error>`; `deleteById` and `exists` return `Effect<Option<string>, Error>`. `exists` selects the persisted ID; callers consume it inside the effect pipeline with `Option` combinators such as `Option.match`, never by boolean coercion or direct `.value` access. When absence is an error, callers MUST map it inside the pipeline; when the target contract is genuinely optional or nullable, callers MUST use `Option.getOrUndefined` or `Option.getOrNull` rather than inspect the `Option`.

For an existing older repository contract that explicitly declares
`Promise<Option<T>>` from `fp-ts/Option`, preserve that installed interface.
Use `O.some` or `O.none` and handle both cases inside `pipe` with
`throwIfNone` or `fold` when appropriate. For an optional or nullable
boundary use `O.toUndefined` or `O.toNullable`. Where the legacy contract
defines these operations, `update` carries a model, and `deleteById` and
`exists` carry the persisted ID. Do not select this compatibility path for a
current NF module.

pgTable declarations belong in src/<module>/core/adapter/<table>.table.ts. Repositories only query, map storage records, and translate storage failures; handlers own absence mapping, defaults, lifecycle, and access policy. Use `typeof TABLE.$inferSelect` for converter aliases and `InferSelectModel<typeof TABLE>` for implemented row shapes; they are equivalent Drizzle select-row representations, so choose the form the TypeScript position requires without introducing a second contract.

For queues and messages, preserve envelope identity and causal metadata across retry or dead-letter handling. Additive version evolution is the default; removal waits for consumer migration. Retry classification distinguishes transient dependency trouble from validation or domain rejection. Terminal failure has an observable code and sanitized diagnostic. Never emit a claim before the durable change that makes it true has committed.

For provider, tool, or sandbox integration, enforce allowed capabilities and explicit input and output contracts. Invalid output, exhausted fallback, cancellation, expiry, and unavailable dependency each resolve to their defined terminal outcome. Retain trace, quota, or cost evidence only at the authorized scope and with redaction. Do not record raw authorization, credentials, prompts, artifacts, or third-party content by default.

## done

The change preserves inward boundaries, scoped durable correctness, compatibility, and safe observed failures.
