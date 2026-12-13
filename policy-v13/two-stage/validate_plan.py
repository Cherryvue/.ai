#!/usr/bin/env python3
"""Dependency-free validation for the strict planner output schema."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

REQUIRED = {
    "status",
    "result",
    "scope",
    "exclusions",
    "decisions",
    "evidenceMap",
    "focusedChecks",
    "validationCommands",
    "acceptanceCriteria",
    "blockers",
}


def nonempty_string(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate(data: object, required_commands: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be an object"]
    keys = set(data)
    if keys != REQUIRED:
        missing = sorted(REQUIRED - keys)
        extra = sorted(keys - REQUIRED)
        if missing:
            errors.append(f"missing properties: {', '.join(missing)}")
        if extra:
            errors.append(f"additional properties: {', '.join(extra)}")
    if data.get("status") not in ("ready", "blocked"):
        errors.append("status must be ready or blocked")
    if not nonempty_string(data.get("result")):
        errors.append("result must be a non-empty string")
    for key in ("scope", "exclusions", "decisions", "acceptanceCriteria", "blockers"):
        value = data.get(key)
        if not isinstance(value, list) or any(not nonempty_string(item) for item in value):
            errors.append(f"{key} must be an array of strings")
    if isinstance(data.get("acceptanceCriteria"), list) and not data["acceptanceCriteria"]:
        errors.append("acceptanceCriteria must not be empty")
    for key, fields in (("evidenceMap", ("path", "symbols", "evidence")),):
        value = data.get(key)
        if not isinstance(value, list):
            errors.append(f"{key} must be an array")
            continue
        for index, item in enumerate(value):
            valid = isinstance(item, dict) and set(item) == set(fields)
            valid = valid and nonempty_string(item.get("path")) and nonempty_string(item.get("evidence"))
            valid = valid and isinstance(item.get("symbols"), list) and all(nonempty_string(symbol) for symbol in item["symbols"])
            if not valid:
                errors.append(f"{key}[{index}] has an invalid shape")
    command_lists: dict[str, set[str]] = {}
    for key in ("focusedChecks", "validationCommands"):
        commands = data.get(key)
        command_lists[key] = set()
        if not isinstance(commands, list):
            errors.append(f"{key} must be an array of strings")
            continue
        if len(commands) > 20:
            errors.append(f"{key} must contain at most 20 commands")
        for index, command in enumerate(commands):
            if not nonempty_string(command) or "\x00" in command or len(command) > 4096:
                errors.append(f"{key}[{index}] must be non-empty, without NUL and at most 4096 characters")
                continue
            if command.strip() in command_lists[key]:
                errors.append(f"{key}[{index}] duplicates a command")
            command_lists[key].add(command.strip())
    if command_lists["focusedChecks"] & command_lists["validationCommands"]:
        errors.append("focusedChecks and validationCommands must have separate owners")
    commands = data.get("validationCommands")
    if data.get("status") == "ready":
        if not isinstance(commands, list) or not (1 <= len(commands) <= 20):
            errors.append("ready plan requires 1-20 validationCommands")
        missing = [command for command in (required_commands or []) if command not in (commands if isinstance(commands, list) else [])]
        if missing: errors.append("missing required validation commands: " + ", ".join(missing))
    elif data.get("status") == "blocked":
        if not isinstance(data.get("blockers"), list) or not data["blockers"] or any(not nonempty_string(x) for x in data["blockers"]):
            errors.append("blocked plan requires at least one non-empty blocker")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("plan", type=Path)
    parser.add_argument("--required-commands-json", default="[]")
    parser.add_argument("--contract", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.plan.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"invalid plan JSON: {exc}", file=sys.stderr)
        return 1
    required_commands=[]
    if args.contract:
        try:
            import tomllib
            required_commands=tomllib.loads(args.contract.read_text())["validation"]["required_commands"]
        except (OSError,KeyError,tomllib.TOMLDecodeError) as exc:
            print(f"invalid contract: {exc}",file=sys.stderr); return 1
    try:
        helper_commands = json.loads(args.required_commands_json)
    except json.JSONDecodeError as exc:
        print(f"invalid required commands JSON: {exc}", file=sys.stderr)
        return 1
    if helper_commands: required_commands=helper_commands
    errors = validate(data, required_commands)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
