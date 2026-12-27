#!/usr/bin/env python3
"""Validate week directory names and coverage for Weeks 001–126."""
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import PHASES, WEEK_RE, repo_root


def main() -> int:
    root = repo_root()
    errors = []
    found = {}

    for _, phase_name, start, end in PHASES:
        phase_dir = root / phase_name
        if not phase_dir.is_dir():
            continue
        for child in phase_dir.iterdir():
            if not child.is_dir() or child.name.lower().startswith("week-"):
                if child.is_dir():
                    match = WEEK_RE.match(child.name)
                    if not match:
                        errors.append(f"Invalid week folder name: {child.relative_to(root)}")
                        continue
                    week_number = int(match.group(1))
                    if not start <= week_number <= end:
                        errors.append(
                            f"{child.relative_to(root)} is outside phase range {start:03d}–{end:03d}"
                        )
                    if week_number in found:
                        errors.append(
                            f"Week {week_number:03d} appears more than once: "
                            f"{found[week_number]} and {child.relative_to(root)}"
                        )
                    found[week_number] = str(child.relative_to(root))
                    if not (child / "README.md").is_file():
                        errors.append(f"Missing README.md: {child.relative_to(root)}/README.md")

    expected = set(range(1, 127))
    missing = sorted(expected - set(found))
    if missing:
        errors.append("Missing week folders: " + ", ".join(f"{n:03d}" for n in missing))

    if errors:
        print("Weekly directory validation FAILED:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("Weekly directory validation PASSED.")
    print(f"Found all {len(expected)} core weekly directories (001–126).")
    print("Phase 20 / Weeks 127–130 are managed with the standalone Capstone III project.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
