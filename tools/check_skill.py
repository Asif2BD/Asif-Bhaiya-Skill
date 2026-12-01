#!/usr/bin/env python3
"""Check SKILL.md frontmatter follows the Agent Skills format."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "asif-bhaiya" / "SKILL.md"

text = SKILL.read_text(encoding="utf-8")
m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
if not m:
    sys.exit("SKILL.md: missing frontmatter")
fields = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
fields = {k.strip(): v.strip() for k, v in fields.items()}
errors = []
name = fields.get("name", "")
if name != SKILL.parent.name:
    errors.append(f"name '{name}' must match the folder name '{SKILL.parent.name}'")
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
    errors.append("name must be lowercase letters, digits and hyphens, at most 64 characters")
desc = fields.get("description", "")
if not desc:
    errors.append("description is missing")
elif len(desc) > 1024:
    errors.append(f"description is {len(desc)} characters, over 1024")
if re.search(r"(?<![\w-])(bhai|bhaiya|apu|apa)(?![\w-])", re.sub(r"`[^`]*`|\"[^\"]*\"", "", text)):
    errors.append("SKILL.md has a lowercase title outside quotes")
if errors:
    print("\n".join("SKILL.md: " + e for e in errors))
    sys.exit(1)
print(f"SKILL.md OK (name {name}, description {len(desc)} characters)")
