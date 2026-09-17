# Operations

## load when

Infrastructure, service, deployment, or configuration operations are involved.

## load with

Load `debugging.md` for incidents.

## rules

Perform read-only preflight for the exact target, current state, authority, dependency, blast radius, recovery path, and post-check. Use the smallest idempotent and recoverable authorized action. Prefer reversible changes, explicit values, narrow targets, backups where data can be lost, and verified health, logs, configuration, and user-visible behavior afterward.

Never use broad destructive commands, unresolved variables or globs, stale assumptions, credential recovery, or stateful mutation without explicit authority. Do not alter protected identity, authentication, authorization, secrets, data, schema, infrastructure, or production-like state merely because automation could do it. Stop on ambiguity, missing recovery, unverified state, or a target outside approved scope.

Operational logging uses JSON on stdout; transport, routing, retries, and Loki delivery remain infrastructure responsibilities. Preserve the existing Keycloak realm and observability data unless an exact mutation or exact volume deletion is authorized.

## done

The authorized operation has a verified target, boundary, recovery path, and post-check.
