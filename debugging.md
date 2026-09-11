# Debugging

## load when

Diagnosing a defect, incident, flaky check, performance regression, or unexpected behaviour. Load the matching technical scope; load `ops.md` for operational state.

## Method

1. State the observed symptom, affected boundary, impact, and exact evidence. Separate facts from hypotheses; never present an inference as fact.
2. Reproduce with the smallest deterministic case, recording inputs, expected/actual result, versions, scope/tenant, correlation IDs and time only when relevant.
3. Trace the causal path: entry point → validation → domain/application → persistence/integration → output/consumer. Inspect contracts, configuration, logs and metrics at the boundary that can disprove the hypothesis.
4. Compare a working and failing case by one meaningful variable at a time. Similar-looking failures need not share a cause.
5. Identify the first invalid state and the contract or safeguard that should have prevented it. A thrown error, null dereference, 500, failed query or bad UI state is not automatically the root cause.
6. Bound blast radius: callers, persisted data, messages, tenants, retries/idempotency, compatibility, security and recovery.
7. Propose the smallest authoritative fix boundary. Do not patch downstream symptoms or multiple layers to hide one defect. A material fix normally needs a public-boundary regression test.

## Evidence discipline

- Prefer current source, reproducible commands, traces, metrics, configuration and documented contracts over memory or guesses.
- Search callers and consumers before changing shared code. Do not recursively inspect unrelated subsystems once the causal chain is established.
- Test each hypothesis against an observable prediction; discard disproved hypotheses instead of accumulating speculation.
- A correlation is not causation. Establish sequence, mechanism and a counterfactual or comparison where practical.
- Treat time, timezone, locale, randomness, cache, process lifecycle, concurrency, retries, queue ordering and partial failure as named variables when relevant.
- Do not blame an external dependency until local input, request and contract are known valid and its boundary demonstrably violates that contract.

## Boundaries

- Diagnosis-only work is read-only: do not repair production-like data, mutate protected state, restart services, change configuration or run destructive recovery merely to investigate.
- Keycloak and configured realms are read-only unless the user authorizes that exact mutation.
- Never expose or request secrets, credentials, access tokens, unnecessary personal data or raw sensitive payloads in logs, tickets or diagnostics.
- Do not weaken validation, authorization, idempotency, transactions, retry/DLQ behaviour, tests or observability to make a symptom disappear.
- For async systems, trace producer, broker, consumer, acknowledgement, retry, dead-letter and durable side effects; do not assume exactly-once delivery.
- For races, name the competing operations, shared state, ordering and invariant; “timing issue” is not a diagnosis.

## Output

A completed diagnosis contains: symptom and scope; reproduction/evidence; root cause and causal chain; violated contract; blast radius; safe fix boundary; regression coverage; containment or recovery status; remaining uncertainty. Distinguish temporary containment from resolution.
