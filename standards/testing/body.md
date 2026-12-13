## Test body

- Integration and prepared unit tests have exactly three groups separated by one blank line: prepare, execute, assert. A genuinely preparation-free unit test may have execute and assert groups. Mutation tests with independent expectations need a prepare group. Add no section comments and no blank line within a group.

- Prepare expected values first, then inputs, doubles, and seed state. Execute one SUT behavior; an immediate repository read-back belongs to the same execute group.

- Verify one assertion concept. When several assertions describe that concept, use `softly` so all failures are reported.

- Keep setup explicit and local. No branching or clever abstractions inside a test; use table-driven cases only for clear repeated variations.

- Register scenarios explicitly. Literal homogeneous `it.each` rows are permitted; generated suites, Cartesian products, `describe.each`, loops that register tests, dynamic builder setters and callback-driven table rows are not. Keep scenario-specific inputs and assertions visible.
