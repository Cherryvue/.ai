# Framework contracts

## Load when

Using, extending, reviewing, diagnosing, or planning an upgrade of a framework
or shared-package API, rule, generator, configuration, or test helper.

## Consumer lookup

Resolve the actual installed package identity, version, public export, and
artifact origin from the consumer worktree. A manifest range, branch head, or
remembered example is not evidence of installed behavior. For linked or
vendored packages, identify the resolved artifact and origin.

Read the installed contract index or local CLI and query an exact public symbol,
entrypoint, rule ID, recipe, generator capability, or configuration key. Use a
bounded listing only to discover an unknown key. Load only relevant semantic
notes, validated examples, and declarations. Record version and contract entry
IDs in the evidence map. Do not retrieve a complete catalog, framework source,
or all examples by default.

Use `nf contract` or `cherryvue-ds contract` when the installed version exposes
it. Detect availability through `--help` or the installed contract index. If an
older package has no contract command, read the exact installed public
declarations, export map, and owning public documentation. Never use internal
source paths or compiled bundles as consumer imports.

For current consolidated NF, resolve all three installed package targets and their digests before lookup. Query exact symbol, rule and recipe keys; check capability availability and required peers. Use `nf inspect` and `nf check` only as bounded advisory evidence, never as the canonical verifier. Do not infer a generator from the package name or historical version: current NF module development uses authorized manual composition. Use declaration fallback only when the installed artifact truly lacks `nf contract`; an explicit contract failure never triggers fallback to another version.

## Authority and fallback

Public declarations and executable rules are authoritative for API and
enforcement. Tested semantic notes are authoritative for supported usage.
Generated indexes are projections, not second definitions. Product source and
specifications remain authoritative for product behavior.

If the exact package is missing, versions disagree, an artifact is corrupt, or
the necessary public contract is absent, report the gap with package identity,
key, and required evidence. Do not substitute another version, infer an API,
or silently scan framework source. Framework-owner work may inspect its own
source, registry, and tests after recording why public evidence is insufficient.

## Handoff

The planner records package identity, artifact origin, contract keys, relevant
entry IDs, fallback used, and validation. The implementer rechecks only those
references on drift. A contract query is evidence, not authority to change a
consumer, execute a generator, modify external state, or bypass a required
gate.
