### Detailed boundary discipline

Parsing and validation happen before business use even when a transport or framework claims a value is typed. Reject malformed identity, date, cursor, enumeration, pagination, signature, scope, and version fields with a stable public result. Keep authenticated scope explicit throughout application and repository calls; never infer an authorization boundary from an unscoped identifier. Validate configuration and persisted flexible documents against their declared policy before they influence execution.

Repository adapters translate storage representation and uniqueness or referential failures into domain-facing outcomes without leaking driver objects. Use summaries or read models for list contracts rather than loading full state without need. Ensure filtering, ordering, and cursors are deterministic. A transaction contains every durable change a retry could otherwise observe halfway through. Workers claim work atomically, persist attempt or lease state when needed, and recover safely after interruption.

Repository methods that return one record which may be absent MUST return `Effect<Option<T>, Error>` using Effect's `Option`; adapters return `Option.some` or `Option.none` and callers handle both cases explicitly. Empty collections remain collections, and nullable fields or optional arguments do not become `Option` without an absent-record boundary.

An optional single repository record is `Effect<Option<T>, Error>`; collections and nullable fields remain their native collection/null contracts. `update` and `deleteById` return the same effectful optional result for expected absence, which handlers map to application exceptions. pgTable declarations belong in src/<module>/core/adapter/<table>.table.ts. Repositories only query, map storage records, and translate storage failures; handlers own defaults, lifecycle, and access policy. Use `typeof TABLE.$inferSelect` for converter aliases and `InferSelectModel<typeof TABLE>` for implemented row shapes; they are equivalent Drizzle select-row representations.

For queues and messages, preserve envelope identity and causal metadata across retry or dead-letter handling. Additive version evolution is the default; removal waits for consumer migration. Retry classification distinguishes transient dependency trouble from validation or domain rejection. Terminal failure has an observable code and sanitized diagnostic. Never emit a claim before the durable change that makes it true has committed.

For provider, tool, or sandbox integration, enforce allowed capabilities and explicit input and output contracts. Invalid output, exhausted fallback, cancellation, expiry, and unavailable dependency each resolve to their defined terminal outcome. Retain trace, quota, or cost evidence only at the authorized scope and with redaction. Do not record raw authorization, credentials, prompts, artifacts, or third-party content by default.

## done

The change preserves inward boundaries, scoped durable correctness, compatibility, and safe observed failures.
