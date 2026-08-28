# Frontend work

## 1. Core principles

- Prefer simple, explicit, readable solutions. Do not optimize for cleverness or minimum line count.
- Do not overengineer or introduce abstractions, components, hooks, providers, utilities, architectural layers, dependencies, or refactors without clear current benefit.
- Reuse existing repository and Cherryvue solutions before creating new ones.
- Follow current source/configuration over stale documentation.
- Keep changes scoped to the task; avoid unrelated or opportunistic refactors.
- Preserve working behavior unless the task explicitly requires changing it.
- Every implementation must be production-quality, maintainable, responsive, accessible, localized, predictable, and consistent with the application.

## 2. Architecture and module boundaries

Preserve:

`app -> routes/modules -> shared`

- Follow existing dependency/conformance gates.
- Features live under `src/modules/<name>` with their local API, components, model, pages, routes, and named public exports from `index.ts`.
- Cross-module consumers use public module APIs; never deep-import internal files.
- Follow established application patterns before inventing new local architecture.
- Do not reference or recreate obsolete/nonexistent starter patterns.

## 3. Cherryvue Design System

`cherryvue/design-system` is the primary UI source of truth.

Before creating UI:

1. reuse an existing Design System component;
2. compose existing primitives;
3. follow an existing application pattern;
4. create something new only when none applies.

Runtime imports must use public Design System entry points such as:

- `/components`
- `/layouts`
- `/patterns`
- `/auth`
- `/tokens`
- `/types`

Never import runtime APIs from the package root, internal paths, or `dist`.

Preserve existing system components/patterns such as shell/layout, branding, context switching, page headers, tables, fields, loading/empty/error states, dialogs, feedback, and status components.

A conformance failure means use the intended system component/pattern; do not rename a local replacement or suppress the rule.

Prefer existing variants/props before wrappers, CSS overrides, or local substitutes.

Generic reusable Cherryvue UI belongs in the Design System; product-specific business UI stays in the product repository.

Preserve Design System:

- spacing,
- typography,
- sizes,
- borders/radii,
- colors/tokens,
- states,
- icons,
- interaction patterns.

UI should remain compact, clean, enterprise-oriented, readable, and information-dense.

Avoid unnecessary shadows, gradients, oversized spacing/cards, rounded containers, separators, decorative hierarchy, arbitrary visual styles, and excessive whitespace.

## 4. Layout, responsiveness and overflow

Use available viewport space efficiently.

- Mobile-first responsiveness is mandatory from ~320 px mobile through tablets, laptops, desktop and wide desktop.
- Do not design for one resolution or patch mobile after desktop.
- Avoid arbitrary `max-w-*` restrictions unless readability requires them.
- Prefer `w-full`, `flex`, `grid`, `flex-1`, `min-w-0`, `min-h-0`, normal flow, Flexbox and Grid.
- Preserve the existing root shell/full-height/flex/min-height/overflow contract.
- Do not use absolute positioning for normal layout; reserve it for genuine overlays/anchored elements.
- Avoid fixed heights unless required.
- Avoid unexplained pixel sizes, offsets, z-indexes, timeouts, widths, heights, or other magic values.
- Keep DOM shallow; every wrapper/container/card must have a reason.
- Avoid nested cards and unnecessary visual containers.
- Never allow accidental page-level horizontal scrolling.
- A page, shell, panel, table body, or similar region should have one intentional overflow owner; avoid competing nested scroll containers.

Explicitly handle responsive behavior for:

- navigation/actions,
- forms,
- tables,
- filters/search,
- tabs,
- dialogs/drawers,
- pagination/toolbars,
- sidebars/charts,
- loading/error/empty states.

When space is insufficient:

- wrap,
- stack,
- collapse secondary actions,
- use established drawers/collapsible patterns,
- use intentional local scrolling,
- hide only genuinely secondary information.

Never remove required functionality/data without an accessible alternative.

Long identifiers, errors, code-like text, tabs and tables must intentionally wrap, truncate, scroll, or provide copy behavior rather than break layout.

## 5. Styling

Use Tailwind CSS and Design System tokens by default.

Do not introduce:

- raw colors,
- unnecessary inline styles,
- arbitrary Tailwind values,
- copied package CSS,
- page-specific global CSS,
- CSS classes that merely alias Tailwind utilities.

Use custom CSS only when Tailwind/system capabilities cannot express the real requirement cleanly.

Preserve existing package `@source` declarations and application CSS imports.

Use a small, consistent spacing vocabulary. Related content should be visually closer than unrelated groups.

## 6. Components, TypeScript and DOM

Do not extract JSX merely because extraction is possible.

Avoid one-use components for simple page-specific:

- titles,
- descriptions,
- headers,
- section headers,
- wrappers,
- containers.

Extract when it provides demonstrated:

- reuse,
- isolated/testable behavior,
- clear domain responsibility,
- substantial complexity reduction,
- independent state/lifecycle,
- reusable UI behavior.

Do not create hypothetical generic abstractions or wrappers that merely forward/rename Design System components.

Generalize only after real repeated use demonstrates a stable abstraction.

Keep files cohesive without fragmenting features into many tiny files. Target one clear responsibility per module.

Use:

- named functional components,
- meaningful domain names,
- predicate-style boolean names,
- strict TypeScript,
- precise domain/generated types,
- explicit readonly contracts where practical.

Avoid:

- `any`,
- `as any`,
- unnecessary assertions,
- vague names,
- large boolean-prop APIs,
- unnecessary prop forwarding.

Treat `unknown` as a boundary type and narrow it explicitly.

Use generated API/Design System types instead of recreating equivalent local types.

Use stable entity-derived React keys, never list indexes for editable/filterable/reorderable collections.

Never render unsafe provider/user HTML or place credentials/tokens in DOM attributes, URLs, logs, copied text, or client storage.

## 7. Tables, collections and forms

### Tables

Use the existing `DataTable` pattern with:

- typed columns,
- stable entity row IDs,
- meaningful captions/labels,
- system sorting,
- pagination,
- actions.

Keep filtering, sorting, pagination and cache semantics aligned with the API.

Distinguish:

- loading,
- fetch failure,
- no records,
- filtered-empty.

Do not replace semantic tables with inaccessible `div` grids merely for responsiveness.

On narrow screens choose intentionally between:

- local horizontal scrolling,
- secondary-column hiding,
- column prioritization,
- established compact presentation.

Never break important relationships or hide required actions/data.

Destructive row actions require applicable permission handling and explicit confirmation when loss is meaningful.

### Forms

Use existing project standards: React Hook Form, Zod and Design System `Field`/controls.

Every control must have appropriate:

- label/name,
- required semantics,
- description,
- error semantics,
- keyboard operation.

Surface validation at the responsible field or form boundary.

Preserve:

- dirty state,
- submitting state,
- user input after recoverable failures,
- explicit button types,
- duplicate-submit prevention,
- focus/error announcement where supported.

Explicitly convert default/edit/API values.

Avoid:

- duplicate schemas,
- controlled/uncontrolled switching,
- resetting dirty forms because of incidental query refetches.

Draft/form state is separate from server state.

Dependent validation belongs to the field owning the constraint.

Cancel/back with unsaved changes should use established confirmation behavior when data loss is plausible.

Large text/file/schema/prompt inputs require limits, format feedback and safe preview behavior. Do not parse or execute arbitrary user content in the browser.

Edit/update flows must preserve concurrency/version fields and expose conflict recovery instead of silently overwriting newer server data.

## 8. Accessibility and interaction

Accessibility is mandatory.

Use semantic HTML, correct heading hierarchy, labels, roles, accessible names and native behavior.

Every interactive flow must support:

- keyboard navigation,
- visible focus,
- focus trapping/restoration where relevant,
- screen readers,
- status/error announcements where supported,
- sufficient contrast,
- correct disabled semantics.

Use ARIA only when native semantics are insufficient.

Do not replace system accessibility with custom keyboard handlers or remove focus styling.

Icon-only actions require accessible labels.

Icons supplement meaning; they must not be the sole essential instruction/action label.

Touch targets must remain usable and sufficiently separated.

Essential functionality must never depend exclusively on hover.

Color must never be the only status/error signal.

Tooltips may supplement but never replace accessible names or essential instructions.

## 9. State ownership and effects

State has one owner:

- API cache owns remote/server truth.
- Form owns draft state.
- Route owns navigable/shareable state.
- Parent owns genuine cross-child coordination.
- Component owns transient local UI state.

Keep state at the narrowest practical scope.

Do not:

- copy query results into local state,
- mirror props/server data into state and reconcile with effects,
- store derivable values,
- introduce global state to avoid trivial prop passing.

Effects synchronize real external systems only.

Effects must clean timers, subscriptions, listeners, requests and globals.

Preserve cancellation/abort behavior.

Do not use effects for calculations possible during render or for synchronizing derivable React state.

Avoid effect → state → effect chains.

## 10. RTK Query, API and async behavior

Keep exactly one RTK Query `appApi`.

Modules extend it through `injectEndpoints`.

- Keep entity/LIST tags narrow.
- Do not reset all server state except for real scope/identity transitions.
- Preserve current debounce, cancellation and request contracts.
- Do not introduce another data-fetching/cache library for an isolated feature.
- Do not manually recreate query `data/loading/error` state already owned by RTK Query.
- Do not scatter API URLs/request logic through presentation components.

Generated OpenAPI types are generator-owned. Fix the API contract/generation instead of hiding mismatches with casts.

Tenant/environment/auth context belongs at the shared API boundary.

Server authorization is authoritative. Frontend checks only improve UX and must never be treated as security.

Do not fetch protected data merely to decide whether a control should be visible.

Async work must:

- cancel or ignore obsolete requests,
- prevent slower stale responses from overwriting newer query/scope/selection/edit intent,
- avoid updates after the owning lifecycle is gone,
- preserve retry/idempotency semantics where applicable,
- expose terminal recovery instead of retrying indefinitely.

Retain prior loaded content during transitions only when it is unquestionably valid for the same scope/query.

Optimistic mutations require:

- scoped cache update,
- rollback,
- server-error recovery,
- an idempotent request boundary.

Otherwise prefer confirmed server refresh.

## 11. Identity, tenant and environment boundaries

Identity/scope transitions are security boundaries.

When login, logout, tenant, environment, or relevant role context changes, clear scope-specific:

- server cache,
- route state where applicable,
- dialogs,
- selections,
- stale UI state,

before rendering data from the next scope.

Never expose data retained from another tenant/environment.

Breadcrumbs, headings, back links and entity context must represent the current scope/entity without leaking previous-scope information.

Keycloak access in this workspace is discovery-only unless exact authorization explicitly permits configuration changes. Frontend work must not modify realms, clients, credentials or authentication flows implicitly.

## 12. Routing, URL state and dialogs

Use the existing React Router/module route contracts.

Do not mount route pages ad hoc in ways that bypass required providers, scope or navigation.

Preserve:

- deep links,
- browser back/forward behavior,
- established route exports.

Put shareable/navigable state in path/query where appropriate:

- resource ID,
- selected entity,
- significant view,
- search,
- filters,
- pagination.

Keep transient hover/open state local.

Treat route parameters and query strings as untrusted UI input:

- decode,
- normalize,
- validate supported values,
- prevent invalid values from creating broken request/update loops.

URL updates must preserve browser-history semantics:

- replace transient typing state where appropriate,
- push meaningful navigable changes.

Missing, forbidden and not-found states should remain distinct when the backend contract can safely distinguish them.

Use system dialogs.

Dialogs must preserve:

- controlled state,
- focus,
- escape/close behavior,
- reachable actions,
- explicit destructive confirmation where required.

Use a dedicated page instead of a dialog for complex/large workflows, many fields, navigation-heavy tasks, or flows that deserve their own URL.

Do not imperatively query/manipulate DOM when React state/refs or Design System APIs cover the requirement.

## 13. Permissions, actions and feedback

Frontend permission checks are UX, not authorization.

Use them to:

- hide/disable unavailable actions safely,
- communicate unavailable functionality where appropriate.

Never disclose protected information while explaining permission availability.

Do not silently no-op unavailable actions.

Use either:

- disabled-with-reason, or
- an explicit permission-denied state,

depending on whether exposing availability is safe.

Prefer one obvious primary action per context.

Secondary actions remain visually secondary.

Destructive/irreversible actions must identify the target/consequence before confirmation when accidental execution could cause meaningful loss.

Do not confirm harmless or trivially reversible actions.

Every mutation needs timely:

- pending,
- success,
- recoverable failure

feedback.

Feedback should identify the affected action/entity and not rely solely on color, animation, or toast.

Errors should explain the next safe action where possible and preserve retry/reload behavior at the correct boundary.

Never discard valid user input because an unrelated/background fetch failed.

## 14. Localization and formatting

All user-facing content must follow the established EN/PL localization system, including:

- labels,
- aria labels,
- statuses,
- enums,
- breadcrumbs,
- validation,
- loading/empty/error copy.

Do not design around current text length or concatenate sentences that may require different translation order.

Use locale/time-zone aware `Intl` utilities for presentation values such as:

- numbers,
- currencies,
- dates/times,
- plurals.

Display operational identifiers exactly; do not locale-format identifiers.

## 15. Search

Preserve the established search contract, including where applicable:

- minimum query length,
- trimming,
- debounce,
- cancellation/abort,
- tenant/environment scope,
- encoded URL state,
- loading/error/empty states,
- entity-to-route mapping.

Prevent stale responses from replacing newer search state.

## 16. Performance

Avoid premature optimization but do not introduce obvious performance issues.

Watch for:

- unnecessary rerenders,
- expensive render-time calculations,
- large lists,
- excessive DOM nesting,
- duplicate API requests,
- oversized client bundles/images,
- unnecessary client components.

Do not add `useMemo`, `useCallback`, `memo`, virtualization or new caches automatically.

Measure/profile before changing render strategy.

Correctness, accessibility and maintainability take priority over micro-optimization.

## 17. Business logic, conditions and comments

Keep substantial business decisions and transformations outside presentation JSX/DOM event plumbing.

Use named derived values and handlers.

Prefer:

- early returns,
- named predicates,
- explicit control flow

over deeply nested ternaries or functional-expression chains.

Split components/functions when real branches/responsibilities obscure behavior, not merely to satisfy line-count goals.

Comments explain only non-obvious:

- product/business constraints,
- architectural decisions,
- external quirks,
- safety invariants,
- workarounds.

Comments explain **why**, never narrate obvious JSX/code or preserve obsolete behavior.

## 18. Dependencies and cleanup

Reuse:

1. Design System/platform capabilities,
2. React/browser APIs,
3. installed packages,
4. small local code,

before adding a dependency.

A new dependency requires a real contract that existing capabilities cannot reasonably satisfy.

Do not duplicate existing:

- routing,
- forms,
- validation,
- date formatting,
- icons,
- accessibility,
- cache,
- modal behavior.

Avoid global event handlers, imperative DOM mutation and `window` state unless required by a platform boundary and cleaned up explicitly.

Never silence lint/conformance problems instead of fixing them.

Completed work must contain no:

- debug logging,
- `debugger`,
- temporary mocks/controls,
- debug-only artifacts,
- commented-out implementations,
- unused imports/components/hooks/variables,
- obsolete styles/tests/code,
- parallel old/new implementation paths.

## 19. Preserve existing behavior

When changing existing frontend code, preserve unless explicitly required otherwise:

- functionality,
- accessibility,
- keyboard/focus behavior,
- localization,
- permissions,
- query parameters,
- navigation/deep links,
- loading/error/empty/success behavior,
- scope isolation,
- API cancellation/cache semantics.

Do not replace correct working behavior solely because another implementation appears locally cleaner.

## 20. Completion rule

Before finishing, verify that:

- existing Design System and repository patterns were reused;
- module/public API boundaries remain valid;
- no unnecessary abstraction/component/dependency was added;
- mobile, tablet, laptop, desktop and wide desktop layouts work;
- overflow has intentional ownership and no accidental page scroll exists;
- tables/forms remain usable on small screens;
- semantic HTML, keyboard, focus, accessible names and touch behavior are correct;
- localization covers all user-facing/accessible text;
- loading/error/empty/denied states are distinct and correct;
- mutations provide pending/success/recovery behavior;
- destructive actions are safely confirmed where required;
- state has one owner and remote truth stays in `appApi`;
- URL state remains navigable/shareable where appropriate;
- stale async results cannot overwrite newer scope/query/edit intent;
- tenant/environment/identity transitions cannot leak previous-scope data;
- generated/API types remain authoritative;
- no unnecessary `any`, assertions, custom CSS, arbitrary values, dead code or debugging code remains;
- business logic is not unnecessarily embedded in JSX;
- existing behavior and contracts remain intact.

When several implementations are valid, prefer the one that is:

1. simpler,
2. easier to understand,
3. more consistent with `cherryvue/design-system` and repository patterns,
4. reusable where real reuse already exists,
5. less abstract where reuse does not exist,
6. more responsive,
7. more accessible,
8. safer across tenant/environment/identity boundaries,
9. easier to maintain and test,
10. less surprising to another developer.

Optimize for clarity, consistency, correctness, maintainability, accessibility, scope safety and predictable behavior—not cleverness.
