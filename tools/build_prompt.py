#!/usr/bin/env python3
"""Build prompts/full-prompt.md from skills/asif-bhaiya/SKILL.md.

The full prompt is the skill without its frontmatter and checklist, so it fits
in a ChatGPT GPT's 8,000-character instructions box, a Slack bot's system
prompt or an AGENTS.md file. Run it after every change to SKILL.md:

    python3 tools/build_prompt.py          # rewrite the file
    python3 tools/build_prompt.py --check  # fail if it is out of date
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "asif-bhaiya" / "SKILL.md"
OUT = ROOT / "prompts" / "full-prompt.md"
LIMIT = 8000  # ChatGPT GPT instructions limit

HEADER = (
    "<!-- Generated from skills/asif-bhaiya/SKILL.md by tools/build_prompt.py. "
    "Edit SKILL.md, not this file. -->\n"
)
FOOTER = "\n(Asif Bhaiya skill by M Asif Rahman, https://ar.bd)\n"


def build() -> str:
    text = SKILL.read_text(encoding="utf-8")
    m = re.match(r"^---\n.*?\n---\n", text, re.S)
    if not m:
        sys.exit("SKILL.md has no frontmatter")
    body = text[m.end():]
    # Drop the checklist and everything after it (credit line), keep the rules.
    body = body.split("\n## Checklist before sending", 1)[0].rstrip() + "\n"
    return HEADER + body + FOOTER


def main() -> None:
    out = build()
    prompt_chars = len(out) - len(HEADER)
    if prompt_chars > LIMIT:
        sys.exit(f"full prompt is {prompt_chars} characters, over the {LIMIT} limit")
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != out:
            sys.exit("prompts/full-prompt.md is out of date: run python3 tools/build_prompt.py")
        print(f"full prompt up to date ({prompt_chars} characters)")
        return
    OUT.write_text(out, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({prompt_chars} characters)")


if __name__ == "__main__":
    main()
