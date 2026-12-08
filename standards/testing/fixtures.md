## Helpers and data

- Use at most one module-local `<module>.helper.ts` per tested module, placed beside that module’s tests in the matching `test/` subtree. Use named exports and explicit concrete return types. Keep it small and scenario-revealing; do not create additional module-local helpers, generic test frameworks, or shared support files without an actual cross-module need. Reusable cross-module infrastructure belongs in `test/support/`, never in module data helpers.

- Files named `<module>.helper.ts` may contain only test data constants, valid/invalid fixtures, named data builders, and expected-value constructors. Setup of Nest integration applications, dependency overrides, and infrastructural lifecycle code belong in `test/support/`, not module-local data helpers. Never define classes, Nest modules, providers, event/message handlers, listeners, or other non-data-building constructs in them, including declarations decorated with `@Injectable()`, `@Module()`, or `@OnMessage()`.

- Use explicit, realistic, deterministic named constants. Every identifier,
  timestamp, quantity, code, name, or other domain value passed to a test-data
  builder must be referenced through a named, field-specific constant, including
  values nested inside object, array, constructor, conditional, or computed
  arguments. Never pass a raw string, number, boolean, `null`, or `new Date(...)`
  expression directly or transitively to a builder. Reuse one constant for the
  same semantic value within a file. Named enum members may remain inline because
  they are already constants. Never generate random IDs/timestamps or depend on
  current time, environment state, process state, or test order.

- A default helper returns a complete valid fixture. Entity, DTO, event, and response fixture helpers take no arguments and use explicit `TEST_\\\*` constants; never pass a domain object or accept overrides. Create descriptive named, parameterless variants for different states instead of numeric suffixes.

- Keep setup inline when used only once or twice. Helpers must expose scenario intent, not hide it.

- Test helper signatures and data contain no `any`, `unknown`, or `undefined`; use concrete types and the project's nullability rules.

- Prefer static fixture resources to dynamically generated files.
