#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from pathlib import Path, PurePosixPath
import sys

REQUIRED={"status","changedFiles","tests","deviations","risks","blockers"}
def safe_relative(value: str) -> bool:
    if not isinstance(value,str) or not value.strip(): return False
    path=PurePosixPath(value.replace("\\","/"))
    return not path.is_absolute() and ".." not in path.parts
def validate(data: object, plan: dict | None = None) -> list[str]:
    errors=[]
    if not isinstance(data,dict): return ["report root must be an object"]
    if set(data)!=REQUIRED: errors.append("report properties must exactly match the schema")
    status=data.get("status")
    if status not in ("complete", "blocked"): errors.append("status must be complete or blocked")
    for key in ("changedFiles","deviations","risks","blockers"):
        if not isinstance(data.get(key),list) or any(not isinstance(x,str) for x in data.get(key,[])): errors.append(f"{key} must be an array of strings")
    if isinstance(data.get("changedFiles"),list):
        for i,path in enumerate(data["changedFiles"]):
            if not safe_relative(path): errors.append(f"changedFiles[{i}] must be a safe relative path")
    blockers=data.get("blockers")
    if status=="complete" and blockers: errors.append("complete report must have no blockers")
    if status=="blocked" and (not isinstance(blockers,list) or not blockers or any(not x.strip() for x in blockers if isinstance(x,str))): errors.append("blocked report requires non-empty blockers")
    tests=data.get("tests")
    if not isinstance(tests,list): errors.append("tests must be an array")
    else:
        for i,item in enumerate(tests):
            if not isinstance(item,dict) or set(item)!={"command","status","details"}: errors.append(f"tests[{i}] has invalid properties"); continue
            if not isinstance(item["command"],str) or not item["command"].strip(): errors.append(f"tests[{i}].command must be non-empty")
            if item["status"] not in ("passed", "failed", "not_run"): errors.append(f"tests[{i}].status is invalid")
            if not isinstance(item["details"],str): errors.append(f"tests[{i}].details must be a string")
        if plan is not None:
            reported: dict[str, str] = {}
            final = {command.strip() for command in plan["validationCommands"]}
            for item in tests:
                if not isinstance(item, dict) or not isinstance(item.get("command"), str):
                    continue
                command = item["command"].strip()
                if command in final:
                    errors.append(f"wrapper-owned validation appeared in implementer report: {command}")
                if command in reported:
                    errors.append(f"duplicate focused check result: {command}")
                reported[command] = item.get("status")
            if status == "complete":
                for command in plan["focusedChecks"]:
                    if reported.get(command.strip()) != "passed":
                        errors.append(f"missing passing focused check: {command}")
    return errors
def main() -> int:
    parser=argparse.ArgumentParser(); parser.add_argument("report",type=Path)
    parser.add_argument("--plan", type=Path)
    args=parser.parse_args()
    try:
        data=json.loads(args.report.read_text())
        plan=json.loads(args.plan.read_text()) if args.plan else None
    except (OSError,json.JSONDecodeError) as exc: print(f"invalid report JSON: {exc}",file=sys.stderr); return 1
    errors=validate(data, plan)
    for error in errors: print(error,file=sys.stderr)
    return bool(errors)
if __name__=="__main__": raise SystemExit(main())
