---
name: framework-upgrade
description: Upgrade a framework dependency with contract comparison.
---

# framework-upgrade

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Treat upgrades as large/risky work and compare exact installed versions and public contracts before changing a project.

For NF final acceptance or delivery, run separate MCP validation after the required full gates and inspect its report. Ordinary upgrade batches use targeted checks. This procedure grants no project-change authority.

1. Record exact old and new artifact identities, package targets and digests, public imports, required peers, rules, recipe availability and generator capability. Compare declarations and relevant examples. Treat missing or mismatched contract evidence as a blocker; a shared version string does not prove compatibility after NF package consolidation.
2. Plan consumer edits from the observed differences and preserve application-owned behavior. Do not copy examples from a different installed version.
3. Upgrade only the approved dependency and affected consumers. Run targeted checks after the coherent batch. At explicitly requested final acceptance or delivery, and before a backend pull request, run the owning project's required build-check, full tests, and canonical verifier; for NF, separately run MCP validation and inspect nested findings and suppressions.
4. Report old/new package versions, contract digest or fallback evidence, changed consumer paths, gate results, and remaining incompatibilities. Do not publish or update other projects without scope.
