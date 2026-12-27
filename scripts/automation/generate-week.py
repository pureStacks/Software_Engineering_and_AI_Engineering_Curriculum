#!/usr/bin/env python3
"""Create a standard weekly learning folder without overwriting existing work."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

WEEK_README = """# Week {number:03d} — {title}

## Learning objectives

- [ ] Objective 1
- [ ] Objective 2
- [ ] Objective 3

## Weekly study plan

| Activity | Planned hours | Actual hours |
|---|---:|---:|
| Lessons, derivations and reading | 6 | 0 |
| Guided exercises and labs | 8 | 0 |
| Independent assignment and project work | 6 | 0 |
| Revision and assessment preparation | 2 | 0 |
| Research and documentation | 2 | 0 |
| **Total** | **24** | **0** |

## Theory and technical notes

Add concise explanations, diagrams, derivations, and references.

## Exercises and labs

Record the problem, approach, implementation, tests, and lessons learned.

## Independent assignment

Describe the requirements, implementation, and acceptance criteria.

## Assessment

Record quiz results, practical exam results, and areas requiring remediation.

## Evidence

Link commits, screenshots, demonstrations, and test output.

## Weekly retrospective

- What did I understand well?
- What was difficult?
- What can I now implement independently?
- What needs revision?
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--week", type=int, required=True, help="Core week number, 1–126")
    parser.add_argument("--title", required=True, help="Human-readable week title")
    parser.add_argument("--phase-dir", required=True, help="Existing phase directory name")
    parser.add_argument("--slug", help="Optional kebab-case week slug")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()

    if not 1 <= args.week <= 126:
        parser.error("--week must be between 1 and 126; Weeks 127–130 belong to Capstone III.")
    phase = (args.root.resolve() / args.phase_dir)
    if not phase.is_dir() or not re.match(r"^\d{2}-", phase.name):
        parser.error("--phase-dir must identify an existing numbered phase directory.")

    slug = args.slug or re.sub(r"[^a-z0-9]+", "-", args.title.lower()).strip("-")
    if not SLUG_RE.fullmatch(slug):
        parser.error("--slug must be lowercase kebab-case.")

    target = phase / f"week-{args.week:03d}-{slug}"
    if target.exists():
        print(f"ERROR: refusing to overwrite existing path: {target}")
        return 1

    target.mkdir(parents=True)
    (target / "README.md").write_text(
        WEEK_README.format(number=args.week, title=args.title), encoding="utf-8"
    )
    print(f"Created weekly learning folder: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
