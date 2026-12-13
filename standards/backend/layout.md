### Source layout

Use a verified NF generator when one is available for the requested module. Otherwise compose the module from the current public NF contracts and the owning project's patterns.

Every NF module has one ownership root. Place `<module>.module.ts` at that root. Put code reused by multiple operations in `core/domain` or `core/adapter`, and operation-specific code in `<operation>/domain` or `<operation>/adapter`. Supported operation names include `create`, `retrieve`, `update`, `delete`, `persistence`, and `drizzle-repository`. Keep internal OpenAPI definitions in the existing `openapi/adapter` location. Create a directory only when it contains real code. A domain directory defines models, invariants, queries, filters, and ports; an adapter directory contains NestJS, HTTP, Drizzle, CLS, and concrete integrations. Domain code MUST NOT import adapter code or depend on those technologies.

Every package `src` MUST contain `src/shared`. Cross-operation commands, events, requests, responses, and DTOs belong under `src/shared/<module>/<category>`, such as `src/shared/client/commands` or `src/shared/client/response`. Shared contracts do not acquire a redundant `core` layer. Put every named type alias and interface in its own file under the owning domain directory, or under its category in `shared`. Technology-specific NestJS and Drizzle configuration or helper types stay in `adapter` when moving them would make `domain` depend on those libraries. Keep code with runtime behavior under the adapter directory, except the module composition file at the module root. Public module entry points MUST list intended exports by name; `export * from` is forbidden.

Backend changes MUST use the `nf-mcp` server shipped by `@cherryvue/nf-tooling` to discover and verify applicable `@cherryvue/nf-*` APIs before local implementation. A confirmed reusable NF gap MUST be implemented under `src/common-lib/<area>/domain` or `src/common-lib/<area>/adapter`, never copied into a feature; promote it to NF only after sufficient stable cross-feature reuse.

Imports form one contiguous block at the start of a source file and MUST be followed by exactly one blank line before the first declaration. Class constructors and methods MUST be separated by one blank line, as must consecutive methods. When a declaration has two or more decorators, every decorator MUST be on its own line directly above that declaration; inline decorator sequences are forbidden.

Every enum belongs in a file containing only that enum and its imports. Exported decorator factories and authorization manifests have JSDoc explaining purpose and behavior. Every `if`, `else`, loop, and other control-flow body MUST use braces, including single-statement bodies.

Author-owned backend names and paths MUST NOT contain resolve or resolver, except required third-party assertion APIs. Imports form one block followed by one blank line; class methods and decorators use separate lines.
