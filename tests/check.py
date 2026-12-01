#!/usr/bin/env python3
"""Check assistant replies against the Asif Bhaiya Skill test conversations.

    python3 tests/check.py                          # validate tests/cases.json only
    python3 tests/check.py tests/sample-outputs.json
    python3 tests/check.py my-outputs.json --verbose

An outputs file is JSON: {"case-id": "the assistant's reply", ...}.
Cases missing from the outputs file are reported as skipped, not failed,
so you can test a few cases at a time.

No dependencies beyond Python 3.8+.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
CASES = HERE / "cases.json"

# Titles must always be capitalised. Ignore text inside code blocks.
LOWERCASE_TITLE = re.compile(r"(?<![\w-])(bhai|bhaiya|apu|apa)(?![\w-])")
TITLE_BEFORE_NAME = re.compile(r"\b(Bhai|Bhaiya|Apu|Apa) [A-Z][a-z]+\b(?<!Bhai or)")
CODE = re.compile(r"```.*?```|`[^`]*`", re.S)

REQUIRED = {"id", "what", "conversation"}
ALLOWED = REQUIRED | {"context", "must_contain", "must_not_contain", "must_match", "must_not_match"}


def load_cases():
    data = json.loads(CASES.read_text(encoding="utf-8"))
    cases = data["cases"]
    errors = []
    seen = set()
    for i, case in enumerate(cases):
        cid = case.get("id", f"#{i}")
        missing = REQUIRED - case.keys()
        extra = case.keys() - ALLOWED
        if missing:
            errors.append(f"{cid}: missing {sorted(missing)}")
        if extra:
            errors.append(f"{cid}: unknown fields {sorted(extra)}")
        if cid in seen:
            errors.append(f"{cid}: duplicate id")
        seen.add(cid)
        if not case.get("conversation") or case["conversation"][-1].get("role") != "user":
            errors.append(f"{cid}: conversation must end with a user turn")
        for field in ("must_match", "must_not_match"):
            for pattern in case.get(field, []):
                try:
                    re.compile(pattern)
                except re.error as exc:
                    errors.append(f"{cid}: bad regex in {field}: {exc}")
        if not any(case.get(f) for f in ("must_contain", "must_not_contain", "must_match", "must_not_match")):
            errors.append(f"{cid}: has no expectations")
    return cases, errors


def check_reply(case, reply):
    problems = []
    prose = CODE.sub("", reply)
    for text in case.get("must_contain", []):
        if text not in reply:
            problems.append(f'should contain "{text}"')
    for text in case.get("must_not_contain", []):
        if text in reply:
            problems.append(f'should not contain "{text}"')
    for pattern in case.get("must_match", []):
        if not re.search(pattern, reply):
            problems.append(f"should match /{pattern}/")
    for pattern in case.get("must_not_match", []):
        if re.search(pattern, reply):
            problems.append(f"should not match /{pattern}/")
    for m in LOWERCASE_TITLE.finditer(prose):
        problems.append(f'title not capitalised: "{m.group(0)}"')
    for m in TITLE_BEFORE_NAME.finditer(prose):
        problems.append(f'title before the name: "{m.group(0)}"')
    return problems


def main():
    cases, errors = load_cases()
    if errors:
        print("cases.json has problems:")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    verbose = "--verbose" in sys.argv
    if not args:
        print(f"cases.json OK: {len(cases)} cases")
        return
    outputs = json.loads(pathlib.Path(args[0]).read_text(encoding="utf-8"))
    passed = failed = skipped = 0
    for case in cases:
        reply = outputs.get(case["id"])
        if reply is None:
            skipped += 1
            if verbose:
                print(f"SKIP {case['id']}")
            continue
        problems = check_reply(case, reply)
        if problems:
            failed += 1
            print(f"FAIL {case['id']}: {case['what']}")
            for p in problems:
                print(f"     - {p}")
        else:
            passed += 1
            if verbose:
                print(f"PASS {case['id']}")
    unknown = set(outputs) - {c["id"] for c in cases}
    for cid in sorted(unknown):
        print(f"WARN outputs has an unknown case id: {cid}")
    print(f"\n{passed} passed, {failed} failed, {skipped} skipped")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
