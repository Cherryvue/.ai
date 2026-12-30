# Instruction package validation

`scripts/validate.py` validates the installable `.ai` package without changing it.

- Exactly the nineteen skills listed in the package catalog must exist with matching front matter.
- Skill references and testing/backend standard references must exist inside the package; external symlinks are invalid.
- `agent.md`, `project.md`, and every skill file must stay within 230 physical lines.
- Each task-selected profile is counted separately: core instructions, one skill, and directly relevant instruction indexes. A selected profile may have at most 1,900 nonblank lines and 8,000 words. The validator must not sum all unrelated skills into one profile.
- The command exits unsuccessfully with actionable errors for any violation and succeeds without writing files when the package is valid.
- `scripts/install.sh` installs all nineteen skills as symlinks, is idempotent, and refuses an existing conflicting target.
