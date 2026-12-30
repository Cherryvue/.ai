# Frontend architecture

## load when

Implementing or reviewing UI, routes, client data flows, user interactions, frontend tests or Design System usage.

## Principles

Use the existing Design System, route/data patterns and package APIs. Prefer explicit, readable local code; do not add abstractions, wrappers, hooks, providers, dependencies, caches or refactors without a present benefit. Never import runtime APIs from package roots, internal paths or `dist` when the documented public entry point exists.

For a framework dependency, load `framework_contracts.md`, resolve the installed artifact and query its public contract before reading framework source. Use framework-owner source only for owner work or a recorded contract gap.

Reuse components and tokens before creating equivalents. Do not extract JSX merely because it can be extracted, create generic forwarding wrappers, or replace working behaviour solely for local neatness. Fix lint/conformance failures at the source; never silence them.

## Layout and accessibility

- Every user-visible application view MUST render an appropriate TopBar. Dashboard views use the full shell TopBar; onboarding, waiting, loading, error, forbidden, not-found, authentication, and other shell-less states use an established minimal TopBar. Removing all top chrome requires an explicit user-approved exception.
- Build responsive layouts from small to large viewports. Avoid accidental horizontal scrolling and competing nested scroll owners; reserve absolute positioning for real overlays/anchors.
- Preserve required actions/data and relationships at every breakpoint. Use semantic HTML and tables for tabular data; do not replace them with inaccessible grids merely for responsiveness.
- In Cherryvue applications, every record table must open a Design System `SidePanel` for preview on row click or through a named keyboard-accessible control. Use the same panel for supported editing. Keep selection and action controls independent of row activation.
- For record list geometry, filters, route navigation and verification, follow the application conformance section in `design_system_wms_workflow.md`. Reference AMS Articles and the matching packaged Storybook pattern.
- Every interactive control has an accessible name, visible focus, keyboard access and meaningful disabled/loading/error state. Icons supplement, never replace, essential meaning. Do not replace native semantics with custom keyboard handling.
- Use contrast, colour, motion and feedback accessibly; do not rely solely on colour, animation or toast. Respect reduced motion and maintain clear focus order.
- Keep interfaces compact, information-dense and readable with consistent spacing, hierarchy, labels, empty/loading/error states and safe retry/reload paths.

## State, data and routes

- Keep derivable state in render; do not use effects for calculations or redundant state synchronisation. Do not add memoisation, virtualization or caches without measured need.
- Use the established query/client boundary; do not scatter URLs/request logic through presentation or manually duplicate data/loading/error state already owned by it.
- Scope server/client data by current identity, tenant and environment. Clear retained protected data on real scope/identity transitions; never show data from another tenant/environment.
- Do not fetch protected data solely to decide control visibility. UI visibility is not authorization: backend authorization remains authoritative.
- Mount pages through established route/provider/navigation composition. Keep missing, forbidden and not-found distinct when the contract supports it.
- Never render unsafe provider/user HTML, execute arbitrary user content, or expose tokens, credentials or protected data in DOM attributes, URLs, copied text, logs or client storage.

## Interaction and resilience

- Validate at trust boundaries and provide actionable, field-appropriate feedback without discarding valid user input after unrelated/background failure.
- Confirm destructive or plausibly lossy actions using existing patterns; do not confirm harmless reversible actions. Never silently no-op unavailable actions.
- Support localisation: do not concatenate translatable sentence fragments or design around current text length.
- Large text/file/schema/prompt inputs need size/format feedback and safe preview; do not parse/execute untrusted content in-browser.

## Identity boundary

Keycloak and configured realms/clients/credentials/flows are discovery-only unless the user explicitly authorizes that exact mutation. Frontend work must not alter them implicitly.

## Validation

Test user-visible contracts: semantics, keyboard/focus, responsive behaviour, permissions, loading/error/empty states and scope isolation. Do not assert CSS classes, implementation DOM structure or framework internals when semantic behaviour proves the contract.
