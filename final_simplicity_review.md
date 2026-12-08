# Final Simplicity Review

Before declaring the task complete, the current authorized implementer inspects
the diff and answers internally:

1. Did I modify anything outside the task?
2. Did I create an abstraction used only once?
3. Did I add code for hypothetical future requirements?
4. Did I duplicate existing repository functionality?
5. Did I create unnecessary files?
6. Did I introduce unnecessary configuration?
7. Did I add unnecessary error handling?
8. Did I change architecture unnecessarily?
9. Can any newly added code be removed while still satisfying the acceptance criteria?
10. Are all acceptance criteria already satisfied?

Remove unnecessary code before finishing.

Do not perform unrelated improvements.

Revalidate a check only when a later relevant change invalidates its evidence.
This review is not a reason to spawn another agent.
