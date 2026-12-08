# Responsibility-based naming

Operational classes use `<Subject><Role>` with a registered role from the
[canonical naming specification](../packages/tooling/spec/responsibility-based-naming.spec.md)
and [registry](../packages/tooling/custom-eslint-rules/utils/responsibility-registry.js).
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

The role registry at `packages/tooling/custom-eslint-rules/utils/responsibility-registry.js`
is closed. Adding a role requires explicit approval and a matching canonical
contract. Do not define local lookalike contracts, implement multiple primary
roles, create artificial components, bypass a rule, or rename public APIs
automatically. Review the real responsibility and SRP semantics separately.
