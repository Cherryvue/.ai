### Models, contracts, and failures

Every domain model, persistence entity, command, query, event, response, list
item, filter, and sort class MUST extend `BuilderModel`, or an approved NF base
class that already extends it, such as `MessageBase`. HTTP requests are
validated plain DTOs and do not extend `BuilderModel`. `FilterableFields` and
`SortableFields` are the only specialized exceptions.

Model-to-persistence-entity converters MUST construct their target with
`TargetEntity.builder()...build()`; `Builder(TargetEntity)` is forbidden.

Keep request, command/query, domain, persistence, event, and response models distinct when their responsibilities differ. Map fields deliberately; do not use unchecked casts, accidental spread mapping, or implicit identity/scope propagation. Make filters, ordering, pagination, nullability, ownership, version, and lifecycle state explicit. Validate every untrusted route value, header, claim, message, callback, persisted document, and environment-derived value before use. Preserve missing versus null semantics where contractual.

Expected failures have stable, safe error codes and mappings. Never turn validation, authorization, or technical failure into a success default or swallow causal evidence. Public diagnostics exclude credentials, tokens, raw sensitive content, internal stacks, and data outside the caller's scope. Authorize existence-sensitive queries before disclosure; verify ownership, state, and expected version before mutation.

Repository query models MUST be classes extending `BuilderModel` in `core/domain/<module>.query.ts`. Repository interfaces MUST live in `core/domain/<module>.repository.ts`, explicitly declare every available method, and never extend a base repository interface. Repository services MUST be imported directly from `<module>-repository.service.ts`; adapter `<module>.repository.ts` files that only re-export a repository service are forbidden. The service implements the domain repository interface. Tables use plural physical names. Inject repository dependencies by their SCREAMING_SNAKE_CASE Symbol token and concrete dependencies by their class token.

Every response DTO extends `BuilderModel`. Every command handler emits one matching past-tense action event after successful persistence. Every POST that creates a resource uses `@SetLocation('/resources/:id')` and `LocationHeaderInterceptor`. Every exception supplies a descriptive SCREAMING_SNAKE_CASE `code`.
