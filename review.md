# Review

## load when

Reviewing code, configuration, tests, architecture, security, performance, accessibility, or a proposed change. Load the matching technical scope and `testing.md` when test evidence matters.

## Evidence-first review

Review the requested diff and its direct contracts, callers, consumers, configuration and tests. Report only defects supported by a reachable path, violated contract, affected consumer or concrete risk; do not manufacture findings, style preferences, generic OWASP possibilities, theoretical races, or validation gaps as defects.

Prefer current source and proved runtime behaviour over inferred intent. Group downstream symptoms under their upstream root cause unless each location independently violates a contract and needs a separate remedy. Do not claim complete correctness beyond the evidence.

Reuse current passing deterministic gates while their files, configuration, and
environment remain unchanged. Review semantic, business, security, and runtime
risk that those gates cannot prove; query only unresolved relevant public
contracts instead of retrieving whole framework catalogs.

Select the matching risk audit in `agent.md` for write determinism, durable consistency, module boundaries or specification compliance. Group related root causes, separate uncertain behavior from confirmed findings, and do not duplicate lint diagnostics.

## Finding bar

Each finding states:

- severity and confidence;
- exact location and the violated contract/invariant;
- reachable trigger and observable impact;
- affected data, user, tenant, consumer or operation;
- smallest authoritative correction and test/validation that proves it.

Severity follows impact and exploitability, not difficulty: critical for broad compromise/data loss; high for authorization, tenant isolation, durable corruption or major outage; medium for meaningful incorrect behaviour; low for bounded defects. Do not inflate severity.

## Review dimensions

- **Correctness:** validation, error mapping, nullability, ordering, compatibility, migrations and caller assumptions. Do not accept casts/coercions that conceal contract mismatches.
- **Security and access:** authenticate and authorize at the protected boundary; visibility is not authorization. Trace scope/tenant propagation; cross-scope leakage is high/critical. Never expose credentials, tokens, secrets or protected data in URLs, logs, errors or client state.
- **Data and async:** check transactions, rollback, idempotency, retries, duplicates, ordering, acknowledgement and DLQ policy. Do not assume exactly-once delivery.
- **Concurrency:** identify competing operations, shared state, interleaving and violated invariant. “Possible race” without a credible execution path is not a finding.
- **Frontend/accessibility:** review user-visible semantics, responsive behaviour, keyboard/focus, labels, contrast, loading/error/empty states, localisation and permissions. CSS/class differences alone are not defects.
- **Architecture:** report layering, ownership, public API, dependency or configuration violations only when they create a present correctness, security, operability or maintainability cost. Do not recommend broad refactors when a smaller correction works.
- **Tests/observability:** require coverage for meaningful public behaviour and regressions, not lines or private implementation. Logs/metrics must support the contract without leaking sensitive data; do not request logging everywhere.

## Output

Lead with findings ordered by severity, then concise residual risks or validation gaps. Include no patch unless asked. If no supported finding exists, say so and name the evidence reviewed.
