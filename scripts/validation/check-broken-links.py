#!/usr/bin/env python3
"""Check relative Markdown links and images; external URLs are not fetched."""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[2]
LINK_RE = re.compile(r"!?\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    root = args.root.resolve()
    errors = []
    checked = 0

    for md_file in root.rglob("*.md"):
        if any(part in {".git", ".venv", "node_modules"} for part in md_file.parts):
            continue
        try:
            content = md_file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{md_file}: cannot read file: {exc}")
            continue

        for match in LINK_RE.finditer(content):
            raw = match.group(1) or match.group(2) or ""
            target = raw.strip()
            if not target or target.startswith("#"):
                continue
            parsed = urlparse(target)
            if parsed.scheme or target.startswith("//"):
                continue
            path_part = unquote(parsed.path)
            if not path_part:
                continue
            destination = (md_file.parent / path_part).resolve()
            checked += 1
            if not destination.exists():
                line = content.count("\n", 0, match.start()) + 1
                errors.append(f"{md_file.relative_to(root)}:{line}: missing {target}")

    if errors:
        print("Local Markdown link check FAILED:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"Local Markdown link check PASSED ({checked} relative links checked).")
    print("External URLs are intentionally not requested by this offline script.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
