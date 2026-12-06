# Agent instruction package

Install Codex skills globally with `bash scripts/install.sh` or into a project with `bash .ai/scripts/install.sh .agents/skills` from its root. Existing project bootstrap remains required. Restart the agent if discovery is stale. Symlinks keep one authoritative copy; ensure the package is accessible in the agent environment. Without discovery, the router reads skills directly. Keep safety, orchestration and mandatory gates in global policy; use skills for procedures and indexes for focused standards.

Run `python3 scripts/validate.py` for structural checks. Benchmark equivalent tasks with the same model, reasoning level and cache conditions before claiming token savings.
