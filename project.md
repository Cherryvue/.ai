# Project evidence

This package contains policy, not facts about a particular repository. Obtain current project facts from authoritative live evidence for every task.

## Discovery

First locate the workspace root, applicable instruction chain, working directory, and version-control boundary. Identify whether the task spans independent worktrees or packages. Inspect status before editing and preserve all unrelated tracked and untracked changes. Never assume a root is a repository, a directory is a package, or a documented command is current.

Build a targeted evidence map from, in order: explicit task requirements; current contracts and live code; manifests and configuration; generated-file ownership metadata; authoritative architecture, runbook, and operational documentation; then supporting readmes. When sources conflict, prefer the higher authority, record the conflict in the plan or diagnosis, and do not blend incompatible rules. Current scripts and proved runtime behavior outrank stale prose.

For a dependency, identify the resolved installed package, exact version, public export, and artifact origin before relying on its behavior. A manifest range, branch head, remembered example, or package name alone is not installed-behavior evidence. Use the dependency's public contract and declarations before source; source is owner evidence only when the task owns the framework or the public contract records a gap.

Search headings, symbols, filenames, imports, references, and manifests before reading long documents. Use maps and indexes as navigation aids, not as proof that code still matches them. Inspect neighboring consumers, producers, schemas, and public contracts only when the proposed change depends on them. Broad exploration is justified only when ownership cannot be established or the task is demonstrably repository-wide.

## Authority and boundaries

Identify the owning module, public entry points, callers and consumers, test conventions, validation commands, compatibility expectations, and deployment or recovery requirements before mutation. Treat generated artifacts, secret-bearing configuration, credentials, production-like data, migrations, infrastructure definitions, and external identity or authorization configuration as protected until their owner and explicit authority are verified.

Read-only inspection of status, health, logs, discovery endpoints, and configuration is allowed when it supplies needed evidence. Do not reset, recreate, bootstrap, import, regenerate, migrate, deploy, or mutate protected state merely because a script, credential, or configuration value exists. Any stateful change needs exact target scope, preflight, recovery plan, and post-check. Stop on ambiguity rather than inventing a replacement pattern.

## Evidence checklist

Before implementation, know where the change belongs, what public or durable behavior changes, which boundary validates it, who consumes it, what must remain compatible, and how to validate it. Preserve durable source-of-truth boundaries: caches, process memory, clients, generated outputs, and documentation do not become authority by convenience. Keep repository-specific facts in repository-owned sources, never in this universal package.

## Change safety

Classify a target before changing it: authored source, generated output, configuration, secret-bearing material, schema, durable data, deployment definition, documentation, or local developer state. Follow the target's ownership contract. If ownership is unknown, inspect narrowly and stop rather than overwriting it. For generated material, change the documented source and use the owning generation path only when authorized. For configuration, distinguish committed defaults from local or deployed state; a checked-in value is not evidence that it is safe to alter.

Trace the smallest end-to-end path that proves ownership: public entry point, input validation, business or presentation behavior, storage or integration, output, and consumer. Search every caller before changing a shared function or contract. Identify which changes are additive, which demand a migration, and which require a compatibility window. Preserve unrelated diffs exactly; never clean a dirty worktree as an incidental implementation step.

When available evidence remains insufficient, state the exact missing source, target, authority, or decision. Do not guess secrets, production state, user intent, access policy, retention, data ownership, release sequence, or rollback mechanics. Evidence is current only for the inspected target and moment; verify cheap, drift-prone facts before relying on them.
