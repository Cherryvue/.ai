---
name: review-tests
description: Audit test quality, coverage, assertions, fixtures and integration composition.
---

# review-tests

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow the governing `agent.md` and `project.md` if not already loaded. All paths below are relative to that root.

Read `review.md`, the testing index and common rules, plus sections matching the test type and boundary. Report evidenced violations, missing public behavior coverage and focused validation; do not edit unless asked.

Check that framework tests exercise the exact public helper and composition documented by the installed contract.
For mutations, check independent complete persisted-state expectations and failure unchanged-state proof through the public repository.
