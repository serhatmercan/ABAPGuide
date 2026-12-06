"""Build ai/AGENTS.md, the compact rule file, from Chapter 20, the rules and the README.

Every rule of sections 1-13 and 15 of docs/ABAP-Development-Rules.md gets one
line. The text is the rule's line in Chapter 20 (20-Best-Practices/README.md):
a bullet that ends with a single "[Rule n.m](...)" link, in a section before
the Scope Note, outside "Refactoring Legacy Code". When Chapter 20 has no line
for a rule, the rule's heading is used and the rule is named on stderr.

After the rules, the section "Where to look" has one line per row of the
README table "Find It Fast": the task, then the linked files as paths from the
guide's root. A row without a link, or a link to a missing file, is an input
error.

--check also checks context7.json, if present: every rule there must end with
"(ABAPGuide Rule n.m)", and n.m must be a rule of the rules document that has a
line in ai/AGENTS.md.

Usage (from any folder; Python 3.10 or later):
    python tools/build_compact_rules.py            write ai/AGENTS.md
    python tools/build_compact_rules.py --check    exit 1 if ai/AGENTS.md is not current
    python tools/build_compact_rules.py --stdout   print the file instead of writing it

Exit codes: 0 success; 1 --check found a difference or a context7.json error, or an input error
(for example two Chapter 20 lines for the same rule, or a "Find It Fast"
row that links a missing file), reported on stderr; 2 invalid command-line
arguments (argparse).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RULES = ROOT / "docs" / "ABAP-Development-Rules.md"
CHAPTER_20 = ROOT / "20-Best-Practices" / "README.md"
README = ROOT / "README.md"
OUTPUT = ROOT / "ai" / "AGENTS.md"
REPOSITORY = "https://github.com/serhatmercan/ABAPGuide"
CONTEXT7 = ROOT / "context7.json"
CONTEXT7_CITE = re.compile(r"\(ABAPGuide Rule (\d+\.\d+)\)")

SKIPPED_RULE_SECTIONS = {"0", "14"}  # purpose and status; deviations from Clean ABAP
SKIPPED_CHAPTER_SECTIONS = ("Refactoring Legacy Code",)  # worked example, cites rules it applies
LAST_CHAPTER_SECTION = "Scope Note"  # checklists and mistakes follow; they cite rules again

HEADER = (
    "# ABAP Development Rules — compact\n"
    "\n"
    "One line per rule. Cite rules by number (Rule 3.12). "
    "Apply them to new and changed ABAP code.\n"
    "\n"
    "Generated from `20-Best-Practices/README.md`, `docs/ABAP-Development-Rules.md` "
    "and the \"Find It Fast\" table of `README.md` "
    f"of ABAPGuide ({REPOSITORY}) by "
    "`tools/build_compact_rules.py`; do not edit by hand. "
    "The rules document holds the binding text and the reasons.\n"
)

MAP_SECTION = "Find It Fast"
MAP_HEADER = (
    "\n## Where to look\n"
    "\n"
    "The files to read for a task. Paths are relative to the root of ABAPGuide. "
    "In a project that copied this file, read them under `../ABAPGuide/` when the guide "
    f"is cloned next to the project, or under {REPOSITORY}/blob/master/.\n"
    "\n"
)
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")

LINE = re.compile(r"^- (?P<text>.+?) — \[Rule (?P<num>\d+\.\d+)\]\([^)]*\)\.?$")


def chapter_lines(text: str) -> dict[str, str]:
    """Return rule number -> Chapter 20 line text; fail on duplicates."""
    lines: dict[str, str] = {}
    section = ""
    for raw in text.splitlines():
        heading = re.match(r"^## \S+ (.*)$", raw)
        if heading:
            section = heading.group(1).strip()
            if section == LAST_CHAPTER_SECTION:
                break
            continue
        if section in SKIPPED_CHAPTER_SECTIONS:
            continue
        match = LINE.match(raw)
        if not match:
            continue
        num = match.group("num")
        if num in lines:
            raise SystemExit(f"error: Chapter 20 has two lines for Rule {num}")
        lines[num] = match.group("text").strip()
    return lines


def topic_map(text: str) -> list[str]:
    """Return one line per row of the README table "Find It Fast"; fail on a row without a valid link."""
    lines: list[str] = []
    section = ""
    rows = 0
    for raw in text.splitlines():
        heading = re.match(r"^## \S+ (.*)$", raw)
        if heading:
            if section == MAP_SECTION:
                break
            section = heading.group(1).strip()
            continue
        if section != MAP_SECTION or not raw.startswith("|"):
            continue
        rows += 1
        if rows <= 2:  # header row and separator row
            continue
        cells = [cell.strip() for cell in raw.strip().strip("|").split("|")]
        paths = LINK.findall(cells[-1])
        if len(cells) != 2 or not paths:
            raise SystemExit(f'error: README "{MAP_SECTION}" row without a task and a link: {raw}')
        for path in paths:
            if not (ROOT / path).is_file():
                raise SystemExit(f'error: README "{MAP_SECTION}" links a missing file: {path}')
        lines.append(f"- {cells[0]}: {', '.join(paths)}\n")
    if not lines:
        raise SystemExit(f'error: README has no "{MAP_SECTION}" table')
    return lines


def build() -> tuple[str, list[str]]:
    rules = RULES.read_text(encoding="utf-8")
    short = chapter_lines(CHAPTER_20.read_text(encoding="utf-8"))
    out = [HEADER]
    missing: list[str] = []
    section = None
    for raw in rules.splitlines():
        sec = re.match(r"^## (\d+) (.*)$", raw)
        if sec:
            section = sec.group(1)
            if section not in SKIPPED_RULE_SECTIONS:
                out.append(f"\n## {section} {sec.group(2).strip()}\n")
            continue
        rule = re.match(r"^### (\d+\.\d+) (.*)$", raw)
        if rule and section not in SKIPPED_RULE_SECTIONS:
            num = rule.group(1)
            if num not in short:
                missing.append(num)
            out.append(f"- {num} {short.get(num, rule.group(2).strip())}\n")
    out.append(MAP_HEADER)
    out.extend(topic_map(README.read_text(encoding="utf-8")))
    return "".join(out), missing


def context7_errors(agents_text: str) -> list[str] | None:
    """Check the rules of context7.json against the rules document and the generated ai/AGENTS.md.

    Every rule must end with "(ABAPGuide Rule n.m)", and n.m must be a rule heading
    of the rules document and a line of ai/AGENTS.md. Returns None without the file."""
    if not CONTEXT7.exists():
        return None
    try:
        rules = json.loads(CONTEXT7.read_text(encoding="utf-8")).get("rules", [])
    except (json.JSONDecodeError, AttributeError) as exc:
        return [f"cannot be read: {exc}"]
    existing = set(re.findall(r"^### (\d+\.\d+) ", RULES.read_text(encoding="utf-8"), re.M))
    in_agents = set(re.findall(r"^- (\d+\.\d+) ", agents_text, re.M))
    errors = []
    for index, rule in enumerate(rules, start=1):
        cited = CONTEXT7_CITE.findall(rule)
        if not cited or not rule.rstrip().endswith(f"(ABAPGuide Rule {cited[-1]})"):
            errors.append(f'rule {index} does not end with "(ABAPGuide Rule n.m)": {rule[:60]}...')
        for num in cited:
            if num not in existing:
                errors.append(f"rule {index} cites Rule {num}, which does not exist")
            elif num not in in_agents:
                errors.append(f"rule {index} cites Rule {num}, which is not in ai/AGENTS.md")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="exit 1 if ai/AGENTS.md is not current")
    group.add_argument("--stdout", action="store_true", help="print instead of writing ai/AGENTS.md")
    args = parser.parse_args()

    text, missing = build()
    if missing:
        print("No Chapter 20 line, rule heading used: " + ", ".join(missing), file=sys.stderr)
    data = text.encode("utf-8")
    if args.stdout:
        sys.stdout.buffer.write(data)
        return 0
    if args.check:
        ok = True
        if OUTPUT.exists() and OUTPUT.read_bytes() == data:
            print("ai/AGENTS.md is current.")
        else:
            print("ai/AGENTS.md is not current; run python tools/build_compact_rules.py", file=sys.stderr)
            ok = False
        errors = context7_errors(text)
        if errors is None:
            print("context7.json: not present, not checked.")
        elif errors:
            for error in errors:
                print(f"context7.json: {error}", file=sys.stderr)
            ok = False
        else:
            print("context7.json: every rule names a rule that exists and is in ai/AGENTS.md.")
        return 0 if ok else 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)
    print(f"Wrote {OUTPUT.relative_to(ROOT).as_posix()} ({len(data)} bytes).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
