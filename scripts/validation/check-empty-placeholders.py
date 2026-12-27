#!/usr/bin/env python3
"""Find empty Markdown files and common unfinished-content markers."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MARKERS = [
    re.compile(r"\bTODO\b", re.IGNORECASE),
    re.compile(r"\bTBD\b", re.IGNORECASE),
    re.compile(r"\bPLACEHOLDER\b", re.IGNORECASE),
    re.compile(r"\[INSERT .*?\]", re.IGNORECASE),
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--strict", action="store_true",
                        help="Return failure when placeholders are found")
    args = parser.parse_args()
    root = args.root.resolve()
    findings = []

    for path in root.rglob("*.md"):
        if any(part in {".git", ".venv", "node_modules"} for part in path.parts):
            continue
        if "elective-mobile-engineering" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8").strip()
        except (OSError, UnicodeError) as exc:
            findings.append((path, f"cannot read: {exc}"))
            continue
        if not text:
            findings.append((path, "empty Markdown file"))
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if any(pattern.search(line) for pattern in MARKERS):
                findings.append((path, f"possible placeholder on line {number}: {line.strip()}"))

    if findings:
        print("Potential unfinished content:")
        for path, detail in findings:
            print(f"  {path.relative_to(root)}: {detail}")
        print(f"\nFound {len(findings)} item(s). Review them; some TODO markers may be intentional.")
        return 1 if args.strict else 0

    print("No empty Markdown files or common placeholder markers found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
