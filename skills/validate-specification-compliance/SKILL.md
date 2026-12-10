---
name: validate-specification-compliance
description: Compare changed behavior and public or durable contracts with the owning specification and observable tests.
---

# validate-specification-compliance

Resolve the package root two levels above this skill directory, following symlinks. Load `agent.md` and `project.md` if needed. Read `review.md`, `backend_arch.md`, `testing.md` and the directly relevant standards. For framework contracts also read `framework_contracts.md`.

Locate the actual owning specification. Build a contract-to-code-and-test evidence matrix for request, response, validation, errors, tenant scope, models, events, persistence and compatibility as applicable. Separate missing behavior, absent proof and spec drift. Do not invent a missing specification or change it to excuse a defect. Report evidenced findings with `review.md` severity and confidence; name scope and residual limits. Audit mode is read-only.
