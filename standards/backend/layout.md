### Source layout

Prefer generating new backend modules with the `nf` CLI shipped by `@cherryvue/nf-tooling`, then edit the generated code to meet the project requirements.

Backend changes MUST use the `nf-mcp` server shipped by `@cherryvue/nf-tooling` to discover and verify applicable `@cherryvue/nf-*` APIs before local implementation. A confirmed reusable NF gap MUST be implemented under `src/common-lib/<area>/domain` or `src/common-lib/<area>/adapter`, never copied into a feature; promote it to NF only after sufficient stable cross-feature reuse.

Imports form one contiguous block at the start of a source file and MUST be followed by exactly one blank line before the first declaration. Class constructors and methods MUST be separated by one blank line, as must consecutive methods. When a declaration has two or more decorators, every decorator MUST be on its own line directly above that declaration; inline decorator sequences are forbidden.

Every enum belongs in a file containing only that enum and its imports. Exported decorator factories and authorization manifests have JSDoc explaining purpose and behavior. Every `if`, `else`, loop, and other control-flow body MUST use braces, including single-statement bodies.

Author-owned backend names and paths MUST NOT contain resolve or resolver, except required third-party assertion APIs. Imports form one block followed by one blank line; class methods and decorators use separate lines.
