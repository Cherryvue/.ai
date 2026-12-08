## Grouping and coverage

- Use at most a root `describe` plus one nested level unless deeper grouping has a concrete readability benefit.

- Prioritize business rules, public APIs, architecture boundaries, failure mapping, and integration points. Do not chase coverage with shallow tests.

- Run the narrowest relevant scope: prefer a named test function, then one test file, and at most the affected module.
