## Unit tests

- Isolate one small unit. Avoid network, database, and filesystem access unless that boundary is the subject.

- Never make a collaborator, dependency, test double, or test-support component the subject under test. Test-only `@OnMessage()` recording handlers are allowed only when the declared subject is the local messaging integration boundary; application emitter tests must not register them.

- Prefer real cheap values, then fakes, then narrowly scoped mocks at external boundaries. Do not mock value objects, pure utilities, or every dependency by default.

- Do not test private methods, framework internals, or third-party library behavior.

- Instantiate through interfaces and constructor DI; keep the dependency graph minimal.

### Converter tests

- Use one public converter per mirrored `<converter>.spec.ts` file. Name the root suite `describe('<Converter> [Unit]')`, create a fresh converter in `beforeEach`, and group cases under `describe('convert')`.

- Prepare the complete expected output first from a deterministic fixture or expected-value helper independent of the converter, then prepare the input. Execute one `convert(input)` call and compare the complete returned value with `toEqual`.

- Cover every mapped field, including nested values, identifiers, tenant IDs, and timestamps. Add cases for distinct mapping behavior such as nullable/optional fields or variants; keep the ordinary all-fields case first.

- Use real inexpensive converter collaborators where practical; mock only external boundaries. Assert the output mapping, not private steps, builder calls, or collaborator call counts.

- Event converters assert the complete event value. Test event publication and routing separately through the real messaging integration path.
