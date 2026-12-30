# Design-system and WMS UI delivery efficiency

## Load when

Changing, reviewing, or validating the Cherryvue design-system packages, their repository-local consumers, or `wms-ui`. Use this scope for the code portion of a Figma-to-code task alongside `figma_workflow.md`. The owning repository's instructions and mandatory validation gates still apply.

## Establish one bounded change map

- Before editing, identify the owning repository and package, its current status, the changed contract, direct producers and consumers, generated files, and the checks required by that owner. Record the map once and update only the affected entries when evidence changes.
- For a design-system change, trace the relevant path from token or component source through generated artifacts, public exports, showcase or generator fixtures, and actual consumers. For a `wms-ui` change, trace the application boundary, shared design-system contract, routing and API callers that the change reaches.
- Search exact symbols and paths first. Read focused file ranges and diffs; do not repeatedly scan the entire monorepo or replay unchanged discovery to gain confidence.
- Preserve unrelated dirty work. If a target such as `wms-ui` lacks its own Git history, create a recoverable, scoped before-state of touched files and compare the final state against it. Treat adding independent Git history as a separate repository decision, not an incidental task step.

## Make coherent changes

- Fix a shared root cause at its owning boundary. Keep related contract, implementation, consumer, and documentation edits in one reviewable cycle rather than making many tiny cycles that each repeat the same gates. After the first coherent fragment, run the narrowest applicable type, lint, or contract check before expanding the cycle.
- Use the owning generator for generated token, CSS, TypeScript, and API artifacts; do not hand-edit generated outputs or regenerate unrelated reports for convenience.
- Reuse existing components and utilities before adding a new dependency or abstraction. Keep changes within the agreed scope and preserve existing user flows and public contracts unless the task explicitly changes them.
- Review the scoped diff after each coherent cycle. Resolve a failure in the smallest affected area; do not rebuild or rerun unaffected packages merely because another package failed.

## Validate with the right scope

- Run the narrowest check that can diagnose the change first, then the mandatory package and final gates required by the owning repository. Do not skip, weaken, or rename a required gate to save time.
- Group edits before an expensive build or browser run. Rerun a gate when a later change can affect its result or an earlier failure needs confirmation; do not repeat a green gate after documentation-only or unrelated work.
- Select browser engines, widths, and interaction paths from the changed behavior and existing acceptance contract. Keep required cross-browser, accessibility, keyboard, responsive, and visual coverage; do not substitute DOM presence or class names for behavior and geometry.
- Review each visual baseline against its specific design and candidate before accepting it. Never bulk-update uninspected snapshots.
- Keep complete command logs in a local evidence file when useful. Return only the command status, relevant failure lines, counts, and artifact path to the agent context; avoid dumping full build logs, generated files, or browser traces into the conversation.
- Record `PASS`, `FAIL`, or `NOT VERIFIED` only from the actual control and evidence. A targeted green check does not imply that a required broader gate passed.

## Finish

- Compare the final diff with the before-state and confirm no unrelated work was overwritten. Report changed contracts, actual checks, remaining risks, and any unverified gate briefly.
- Stop further scans and optional tests once the requested behavior and required gates are satisfied.

## Application conformance

Before implementing a screen, identify its application pattern and inspect the
installed Cherryvue contract. Use the matching Application Patterns story from
the same runtime archive. Verify package version, source revision and archive
digest when a Storybook example guides an application change.

Use the record-list mode of ListPageTemplate for flush geometry and a single
pinned paginator. Use AppliedFilterBar for explicit Apply and Reset. Keep page
actions in PageHeader and record editing and preview in SidePanel. Link peer
collections from Sidebar routes and set the external destination property for
cross-application actions.

Scaffold new entity lists through the installed tooling. Add affected paths and
capabilities to the application's browser fixture inventory. Run static
`cherryvue-ds check` and browser `cherryvue-ds verify` for the scoped routes.
Use deterministic application-owned fixtures and retain results from desktop,
portrait and short landscape viewports. Declare genuine capability exceptions
in the ADR and inventory. Evidence includes source revision, artefact digest,
route coverage, product findings and setup errors.
