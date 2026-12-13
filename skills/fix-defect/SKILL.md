---
name: fix-defect
description: Repair a confirmed defect and add public-boundary regression coverage.
---

# fix-defect

Locate the package root from this skill's directory (two levels above it, resolving symlinks). Follow the governing `agent.md` and `project.md` if not already loaded. All paths below are relative to that root.

Apply `diagnose-defect` if the cause is not yet established. Follow task sizing, implementation and testing rules; correct the authoritative boundary, not downstream symptoms. Validate the regression and review the diff.

Use the installed framework contract to confirm the affected public symbol or rule.
