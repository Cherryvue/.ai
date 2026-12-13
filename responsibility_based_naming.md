# Responsibility-based naming

Operational classes use `<Subject><Role>` with a registered role from the
`responsibility-naming` contract of the exact installed NF version.
They implement the matching canonical contract from
`@cherryvue/nf-contracts/responsibility`, expose one public primary method with
the registry method name, and keep helpers private or protected. A production
file contains one operational class and uses its kebab-case class name.
Injected responsibility dependencies use lower camel case role names. Generic
`Service`, `Manager`, `Helper`, `Util`, `Utils`, and `Utility` suffixes are
forbidden for operational classes.

Framework and architectural classes are excluded only through explicit rule
configuration. Tests, generated files and declaration files are excluded by
their configured paths. Static rules do not replace semantic SRP review.

The role registry is closed. Adding a role requires explicit approval and a
matching canonical contract. Do not define local lookalike contracts, implement
multiple primary roles, create artificial components, bypass a rule, or rename
public APIs automatically. Review the real responsibility and SRP semantics
separately. Framework-owner work may read the owner specification and registry
when the installed contract is incomplete; consumers use the contract-first
lookup in `framework_contracts.md`.
