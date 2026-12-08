### Integrations, security, and compatibility

External services receive only permitted context and have explicit timeouts, retry bounds, health or fallback policy, safe diagnostics, and terminal outcomes. Fallback never weakens capability, authorization, or output constraints. Validate management configuration at creation or publication as well as at execution. Use immutable versions or snapshots where reproducibility matters; terminal states do not regress.

Use least authority, secret references, allowlists, redaction, retention, and audit records appropriate to the project. Observability records lifecycle, latency, error class, retry or fallback, queue health, validation failure, and cost or quota with safe labels. Before changing a public route, message, schema, table, or published format, identify producers, consumers, compatibility direction, rollout sequence, and partial-deployment recovery. Prefer additive evolution and tolerant readers until removal is verified.
