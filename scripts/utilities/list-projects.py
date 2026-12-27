#!/usr/bin/env python3
"""List Markdown links from the standalone project portfolio index."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "00-programme-management/portfolio-index/standalone-projects.md"
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def main() -> int:
    if not INDEX.is_file():
        print(f"Portfolio index not found: {INDEX.relative_to(ROOT)}")
        print("Create it and add project links in Markdown format: [Project](URL).")
        return 1

    content = INDEX.read_text(encoding="utf-8")
    matches = LINK_RE.findall(content)
    if not matches:
        print("No Markdown project links found in the portfolio index.")
        return 0

    print("Standalone project links")
    for title, url in matches:
        print(f"- {title}: {url}")
    print(f"\nTotal links: {len(matches)}")
    print("This utility lists links; it does not verify repository ownership or availability.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
