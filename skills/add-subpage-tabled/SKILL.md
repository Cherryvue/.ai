---
name: add-subpage-tabled
description: Create and wire a frontend subpage at a requested route with a data table and record side panel, following the Administration → Integrations pattern. Use for add-subpage-tabled or requests for a similar list-and-details subpage.
---

# Add a table subpage

Implement and verify the page in the active frontend. Accept the skill name with or without a leading dollar sign. Read `frontend_arch.md` and `framework_contracts.md` from the shared instruction package.

```text
$add-subpage-tabled <path/to/new/subpage> [additional details]
$add-subpage-tabled administration/integrations
$add-subpage-tabled administration/webhooks Show name, URL and status. Read-only preview with a status filter.
```

## Resolve the destination

- Treat the first argument as an application route. Preserve the remaining text as free-form requirements, including multiple lines. Explicit details override pattern defaults. Trim surrounding slashes and preserve nested segments. Reject origins, traversal, query strings and fragments as destinations.
- Resolve the frontend from the active workspace, router and parent navigation. Ask for the missing path or target app only when ambiguous. Never derive a filesystem write path or API endpoint directly from the argument.
- Check static, nested and resource-driven routes and aliases. Reuse an existing page for requested changes. If the route already satisfies the request, verify and report it without adding a duplicate. Preserve unrelated work and flag conflicting ownership.

## Match the current Integrations experience

Trace Administration → Integrations through navigation, translations, route definitions and tests in the target application. It may be a resource group. Identify the list, table query state, row actions, panel and data client. If absent, use the closest local list with the behavior below.

The AMS reference route is `/administration/integrations`. In that frontend, start at `src/modules/administration/administration-route.tsx` and follow `integration-table-columns.tsx`, `integration-preview.tsx` and `integration-create-panel.tsx` in the same directory. Reuse the table and panel interactions. AMS demo records and page-local mutations belong to that reference. Use the target application’s data and authorization contracts.

## Build the complete page

1. Follow the target project's instructions and installed public component contracts. For a new Cherryvue module use the supported generator when applicable, preview its targets and wire the app-owned behavior. Reuse the shell, header and existing list pattern (typically `ListPageTemplate`, `DataTable` and `SidePanel`). Register the exact route, parent navigation, active state, breadcrumbs and localized labels using existing conventions.
2. Derive fields, stable row ID, detail data and permitted actions from the requested details and real application contracts. Use existing scoped clients and permission checks. If no data contract exists, implement the independent page structure and empty table, report the missing binding and ask for the smallest missing decision. Never invent production endpoints, successful writes or sample records.
3. Match supported toolbar actions, search, filters, sorting, pagination and row menus. Preserve server-side query semantics. Show loading, retryable errors and an empty collection with table headers and controls intact. Keep permission failures distinct from empty results.
4. Open the selected record in a labelled side panel from the row and a keyboard-accessible action. Keep row menu clicks independent. Reuse existing URL state where supported (in AMS, `panel=preview&id=…`). Preserve unrelated parameters, list position and query state on close. Handle Escape, focus return, back/forward navigation and missing records. Clear stale selections on scope changes.
5. Include create, edit or destructive actions only where requested or established by the resource and permitted by the API. Respect read-only details. Reuse validation, unsaved-change protection, pending states, confirmations and list refresh behavior.

## Verify

Run the owning frontend's focused tests, lint, type checks and required gates. Exercise direct navigation and sidebar entry, empty/error states, filtering then opening the correct record, keyboard close and focus return, preserved table state and restricted access. Check narrow and desktop layouts in a browser when available. For mutations test success and failure. Report the route, changed files, working actions, checks and any unverified behavior.
