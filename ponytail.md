# Ponytail full

## load when

Implementing or designing a code change. Never load or apply this scope when modifying the `.ai/` package.

## load with

`testing.md` and matching technical scope.

## rules

Understand flow and callers, then take the first sufficient rung: YAGNI; reuse; standard library; native platform; installed dependency; one line; minimum new code. Fix a shared root cause, prefer deletion and fewest files, and reject speculative abstractions, configuration, dependencies, boilerplate, and later-scaffolding. Never weaken validation, security, accessibility, or data-loss prevention. Add a `ponytail:` comment only for a real ceiling and its upgrade trigger.

## done

Nontrivial logic has the smallest runnable check; trivial documentation edits do not run product tests.
