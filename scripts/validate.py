from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
errors = []
for path in sorted((root / "skills").glob("*/SKILL.md")):
    content = path.read_text()
    if not content.startswith(f"---\nname: {path.parent.name}\ndescription: ") or "\n---\n" not in content:
        errors.append(f"Invalid skill metadata: {path}")
    for ref in re.findall(r"`([\w./-]+\.md)`", content):
        if not (root / ref).is_file():
            errors.append(f"Missing reference: {path}: {ref}")
for name in ("testing.md", "backend_arch.md"):
    for ref in re.findall(r"`(standards/[\w./-]+\.md)`", (root / name).read_text()):
        if not (root / ref).is_file():
            errors.append(f"Missing reference: {ref}")
if errors:
    raise SystemExit("\n".join(errors))
print("Skill metadata and references OK")
