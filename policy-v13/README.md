# Codex policy v13 backup

This snapshot preserves the global instructions, two agent roles, CLI runner,
project template, plan and report schemas, and validators. It records
`gpt-6.3-astra` with `medium` reasoning for the primary agent and
`gpt-6.2-sol` with `medium` reasoning for both staged roles. Keep this archive
at `.ai/policy-v13`. The active router does not load it as task instructions.

## Prerequisites

Use Python 3.11 or newer, Git, and a Codex CLI installation that supports the
configured models, structured output, and a local no-network sandbox. Use the
current repository's effective instructions. If the task uses Cavemem, keep
its existing setup and decision-memory contract.

The snapshot omits machine-local registry data, installer manifests, runtime
logs, user configuration, and credentials.

## Use the snapshot

Set the path to the checked-out `.ai` package and select a repository with an
existing `.codex/two-stage.toml` contract.

```sh
export CODEX_SHARED_AI_ROOT="/absolute/path/to/.ai"
python3 "$CODEX_SHARED_AI_ROOT/policy-v13/two-stage/two_stage.py" run \
  --repo /absolute/path/to/repo --plan-only "Describe the approved task"
```

Omit `--plan-only` when you intend to run both stages and the contract's final
validation. If the repository lacks a contract, review the project template
and use the wrapper's `init --dry-run` before changing the project setup.

## Restore to an existing installation

Back up the active files. Merge or copy the backup's `AGENTS.md`,
`agents/*.toml`, and `two-stage/*` into the corresponding locations under
`CODEX_HOME` (defaults to `~/.codex`). Keep any governing instructions that
the installation still needs. Replace `$CODEX_SHARED_AI_ROOT` references in
the restored global instructions with the team's actual shared package path.
Keep the same environment variable exported for the restored runner. Adjust
the Cavemem contract path if that optional installation differs.

Use the existing Codex CLI launcher or install `bin/codex-two-stage` in a
directory on your PATH. In the effective Codex configuration, keep the primary
model at `gpt-6.3-astra` and the reasoning level at `medium`. Load the restored
planner and implementer role files. Reconcile any existing local installer
manifest with the restored paths and hashes before running its `doctor` check.

The only workflow portability substitutions are the package location and
user-local paths. The archived runner takes `CODEX_SHARED_AI_ROOT` and defaults
to the enclosing instruction package when run in place. The stage ordering,
sandbox modes, quality gates, schemas, and model pins match v13.
