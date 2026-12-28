### Models, contracts, and failures

Every class that represents durable or internal application data MUST extend
`BuilderModel`, or an approved NF base class that already extends it, such as
`MessageBase`. This includes domain models, persistence entities, commands,
queries, events, responses, list items, filters, and sort classes. Request DTOs
are the transport exception: they are ordinary validated classes and MUST NOT
extend `BuilderModel`, expose builders, or be represented as
`Omit<Request, 'toBuilder'>`. `FilterableFields` and `SortableFields` are the
only specialized exceptions.

Model-to-persistence-entity converters MUST construct their target with
`TargetEntity.builder()...build()`, directly or through a mapper strategy.
For matching data fields, `@MapTo(TargetEntity)` with `DefaultConverter` and
the plain strategy satisfies this requirement. Keep the repository role
decorator where required. `Builder(TargetEntity)` is forbidden.

An existing model or command may express complete prepared write intent; do not add a carrier only to restate it. Use a dedicated converter where the NF contract requires one. Converters choose application-owned values and map fields deliberately; persistence adapters only translate supplied state and storage outcomes. Preserve the existing `BuilderModel` and Effect/Option contracts.

Operation `*Parameters` and composite `*ResponseData` contracts MUST be
`BuilderModel` classes and callers MUST construct them with
`Contract.builder()...build()`, never object literals. A controller MUST pass
the complete transport and identity context to its converter and MUST NOT patch
the converted result with `toBuilder()`.

Keep request, command/query, domain, persistence, event, and response models distinct when their responsibilities differ. Map fields deliberately; do not use unchecked casts, accidental spread mapping, or implicit identity/scope propagation. Make filters, ordering, pagination, nullability, ownership, version, and lifecycle state explicit. Validate every untrusted route value, header, claim, message, callback, persisted document, and environment-derived value before use. Preserve missing versus null semantics where contractual.

Expected failures have stable, safe error codes and mappings. Never turn validation, authorization, or technical failure into a success default or swallow causal evidence. Public diagnostics exclude credentials, tokens, raw sensitive content, internal stacks, and data outside the caller's scope. Authorize existence-sensitive queries before disclosure; verify ownership, state, and expected version before mutation.

Every expected exception retains its cause. Direct exceptions MUST be constructed and thrown at the decision site; named functions whose only effect is throwing an exception are forbidden. A scoped existence pre-check MUST make an expected unique conflict explicit before the write; the database constraint and its stable `UniqueConstraintViolationError` mapping MUST remain authoritative for concurrent writes. This does not authorize an existence preflight for deletion, which uses one atomic `deleteById`. Models in handlers and repository services are created by dedicated converters, and a nested transformation passed to a builder is first assigned to a named intermediate value.

Repository query models MUST be classes extending `BuilderModel` in `core/domain/<module>.query.ts`. Repository interfaces MUST live in `core/domain/<module>.repository.ts`, explicitly declare every available method, and never extend a base repository interface. Repository services MUST be imported directly from `<module>-repository.service.ts`; adapter `<module>.repository.ts` files that only re-export a repository service are forbidden. The service implements the domain repository interface. Tables use plural physical names. Inject repository dependencies by their SCREAMING_SNAKE_CASE Symbol token and concrete dependencies by their class token.

The repository query is the only list query. A `QueryRequestTo<Module>QueryConverter` maps the parsed HTTP request directly to that query, and `<Module>QueryHandler.handle(<Module>Query)` passes it to the repository. Redundant `List*Query` wrappers and repository `findAllByQuery` overrides that only delegate to the base implementation are forbidden. `QueryRequest.pagination` is an optional cursor/page input union from `@cherryvue/nf-contracts`; converters pass it through directly. The repository applies its own default page and page size. Controllers do not reconstruct pagination variants or select repository defaults.

Tenant and client repository scopes come from CLS, not caller-supplied repository filters or raw HTTP headers. An authorized `AuthScopeProvider` supplies `AuthScope.tenantId` and, for client-tenanted operations, `AuthScope.clientId`; HTTP composition copies the authenticated snapshot into CLS. Background operations establish an explicit scoped CLS run. Repositories reject missing scope and caller-supplied scope fields before database access.

`@QueryRequest({ filterClass, sortClass })` owns filtering and sorting parsing; controllers do not pass parser callbacks. Either class may be omitted when the endpoint does not support that part of the query contract. Pagination and response headers retain their existing HTTP representation.

Every response DTO extends `BuilderModel`. Every command handler emits one matching past-tense action event after successful persistence, and a variable holding a built `*Event` ends in `Event`. Every POST that creates a resource uses `@SetLocation('/resources/:id')` and `LocationHeaderInterceptor`. Public routes use `@AllowPublicAccess()`. `@UseMessageOutbox()` establishes the transactional outbox boundary. Inject the publisher with `@InjectMessageOutboxPublisher()` and call `publish` with the registered route and envelope. Behavior decorators use imperative names; `@WithPermission()`, `@OnMessage()`, and `@OnMessageInbox()` are the explicit established exceptions. Every exception supplies a descriptive SCREAMING_SNAKE_CASE `code`.
