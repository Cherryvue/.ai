---
name: validate-module-boundaries
description: Audit changed module ownership, dependency direction, application and persistence boundaries, and unnecessary abstractions.
---

# validate-module-boundaries

Resolve the package root two levels above this skill directory, following symlinks. Load `agent.md` and `project.md` if needed. Read `review.md`, `backend_arch.md`, `standards/backend/layout.md`, `standards/backend/boundaries.md`, `standards/backend/contracts.md`, `standards/backend/boundary-discipline.md` and `responsibility_based_naming.md`.

Trace changed imports, public contracts, DI providers, controller delegation, read operations and cross-module calls. Reuse automatic diagnostics; review semantic ownership and real consumers rather than reporting checked folder or style facts twice. For each finding give exact location, violated boundary, reachable consequence and minimal authoritative fix in the `review.md` format. Audit mode is read-only.
