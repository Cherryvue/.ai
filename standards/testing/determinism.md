## Determinism and cleanup

- Never assert elapsed wall-clock time or synchronize with `sleep`, `setTimeout`, fixed polling, or interval delays. Use events/promises, health checks, ready probes, or fake timers.

- Configure fake timers in `beforeEach` and restore real timers in `afterEach`; always close timers, intervals, subscriptions, servers, containers, and open handles.

- Never increase timeouts, use `--runInBand`, or use `--forceExit` to hide leaks or races. Fix the cause.

- Use dynamic ports. Do not coordinate Docker lifecycle with fixed delays.

- No shared mutable state or cross-test dependencies. Every test and file passes alone and in arbitrary order.

- Production code exposes no test-only `reset\\\*`, `clear\\\*`, or `flush\\\*` API. Obtain fresh injectable instances instead.
