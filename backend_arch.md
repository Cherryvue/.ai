<!-- cspell:words Liquibase reslover -->

# Backend work

## load when

Backend code, contracts, persistence, events, runtime work, or backend tests are involved.

## load with

Load the matching task scope and `testing.md` for a change; use `plan.md` before an unassigned mutation.
When a framework dependency is involved, also load `framework_contracts.md` and use its exact installed public contract before framework source.

## rules

Read only applicable sections in full. Common rules and relevant validation gates are mandatory; consult every relevant specialized section.

- Naming: `standards/backend/naming.md`
- Source layout: `standards/backend/layout.md`
- Boundaries and composition: `standards/backend/boundaries.md`
- Models, contracts, and failures: `standards/backend/contracts.md`
- Durable correctness: `standards/backend/persistence.md`
- Integrations, security, and compatibility: `standards/backend/integrations.md`
- Detailed boundary discipline: `standards/backend/boundary-discipline.md`
