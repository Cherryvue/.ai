### Naming

Authored backend source, tests, scripts, and paths MUST NOT contain the case-insensitive typo `reslover`, including within longer names. Generated output, dependency/vendor names, and required tool configuration keys are exempt.

Authored backend method names MUST NOT end in `ByTenant`; accept tenant parameters explicitly and use names such as `findAllBy` when appropriate.

Permission codes are exported `PERMISSION_*` constants and every `WithPermission` uses a constant, not a literal.
