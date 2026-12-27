#!/usr/bin/env python3
"""Validate the 19 numbered learning phase directories and their week ranges."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import PHASES, repo_root


def main() -> int:
    root = repo_root()
    errors = []
    for number, expected_name, start, end in PHASES:
        expected = root / expected_name
        matches = [
            p for p in root.iterdir()
            if p.is_dir() and p.name.startswith(f"{number:02d}-")
        ]
        if not expected.is_dir():
            if matches:
                errors.append(
                    f"Phase {number:02d}: found {matches[0].name}, expected {expected_name}"
                )
            else:
                errors.append(f"Phase {number:02d}: missing {expected_name}/")
            continue
        readme = expected / "README.md"
        if not readme.is_file():
            errors.append(f"Phase {number:02d}: missing {expected_name}/README.md")

        actual_weeks = set()
        for child in expected.iterdir():
            if child.is_dir() and child.name.startswith("week-"):
                try:
                    actual_weeks.add(int(child.name.split("-", 2)[1]))
                except (IndexError, ValueError):
                    errors.append(f"Invalid weekly directory name: {child.relative_to(root)}")

        unexpected = sorted(w for w in actual_weeks if not start <= w <= end)
        if unexpected:
            errors.append(f"Phase {number:02d}: week(s) outside expected range: {unexpected}")

    if errors:
        print("Phase directory validation FAILED:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("Phase directory validation PASSED.")
    print("Found all 19 expected phase directories. Week folders are checked separately.")
    print("Phase 20 / Weeks 127–130 are intentionally excluded from this monorepo phase list.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
