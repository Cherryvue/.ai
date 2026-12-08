## Test body

- Every test has exactly three groups separated by one blank line: prepare, execute, assert. Add no section comments and no blank line within a group.

- Prepare expected values first, then inputs, doubles, and seed state. Execute one SUT behavior; an immediate repository read-back belongs to the same execute group.

- Verify one assertion concept. When several assertions describe that concept, use `softly` so all failures are reported.

- Keep setup explicit and local. No branching or clever abstractions inside a test; use table-driven cases only for clear repeated variations.
