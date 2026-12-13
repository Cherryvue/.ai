# Figma workflow and context efficiency

## Load when

Creating, editing, reviewing, or reconciling a Figma design or library; implementing code from a specific Figma design; or accepting Figma visuals and prototypes. This scope complements the applicable Figma tool skills and does not replace their API, safety, or permission instructions.

## Prepare a bounded work map

- Identify the exact file, pages, component families, source requirements, and acceptance criteria before mutation. Resolve a small edit locally; use a requirement-to-node map for multi-family work.
- Inventory relevant page and component IDs once. Record created and changed IDs, dependencies, and verified milestones in a ledger so work can resume without a full scan.
- Inspect only the nodes and properties needed for the next decision. When IDs are known, read those IDs; do not repeatedly dump the entire document or page hierarchy.
- Check existing variables, styles, components, and supplied assets before creating equivalents. Keep instances linked and vector assets editable when the task requires an editable library.

## Execute in coherent batches

- Group dependent edits by foundation, component family, screen, or prototype flow. Perform related node changes in one bounded script or tool batch when the API supports it; keep dependent batches sequential and avoid parallel Figma mutations.
- Make each batch idempotent: check recorded IDs and current canvas state before creating nodes. After a partial failure, inspect the affected IDs before retrying; never blindly replay a mutation.
- Return compact results from tool calls: IDs, counts, relevant bounds, changed properties, failures, and next dependencies. Save large node trees or diagnostic payloads to an artifact only when a later audit needs them. Do not echo full JSON, SVG data, or image encodings into the conversation.
- Preserve completed, verified work. Repair the smallest failing batch rather than rebuilding unrelated sections.

## Verify at milestone boundaries

- After each completed component family or screen group, check its structure and representative states at native size. At final acceptance, check the full required variant, breakpoint, content, and interaction matrix.
- Compare screenshots with the correct Figma frame and source reference. Measure native geometry and inspect visual differences; do not treat a matching name, node count, or passing manifest as visual proof.
- Run required prototype flows in presentation mode. A recorded reaction is not proof that the interaction works. Check browser access before playback; if access fails, continue independent work and mark that control `NOT VERIFIED` instead of repeatedly retrying an unchanged connection.
- Record each required control as `PASS`, `FAIL`, or `NOT VERIFIED` with its node/frame ID and evidence. Never promote an unchecked item to `PASS`, and never approve a visual baseline without inspecting its specific candidate.
- Keep verification proportional during construction: inspect representative states after a batch, then perform the complete acceptance pass once the related system is assembled. Do not skip mandatory accessibility, responsiveness, or prototype checks to save time or tokens.

## Finish

- Reuse the ledger to audit only changed or unresolved areas after interruption. Stop optional inspection once the acceptance criteria have evidence and no required failure remains.
- Report what was verified, what remains unverified, and the exact blocker or risk. Distinguish static structure checks from visual comparison and executed prototype behavior.
