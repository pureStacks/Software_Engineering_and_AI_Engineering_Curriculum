#!/usr/bin/env python3
"""Create a numbered phase directory and its weekly README placeholders."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--number", type=int, required=True, help="Phase number, 1–19")
    parser.add_argument("--title", required=True)
    parser.add_argument("--start-week", type=int, required=True)
    parser.add_argument("--end-week", type=int, required=True)
    parser.add_argument("--slug", help="Optional kebab-case phase slug")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()

    if not 1 <= args.number <= 19:
        parser.error("Only phases 1–19 are created in this learning monorepo.")
    if not (1 <= args.start_week <= args.end_week <= 126):
        parser.error("Week range must be within 1–126.")
    slug = args.slug or re.sub(r"[^a-z0-9]+", "-", args.title.lower()).strip("-")
    if not SLUG_RE.fullmatch(slug):
        parser.error("--slug must be lowercase kebab-case.")

    root = args.root.resolve()
    target = root / f"{args.number:02d}-{slug}"
    if target.exists():
        print(f"ERROR: refusing to overwrite existing path: {target}")
        return 1

    target.mkdir(parents=True)
    (target / "README.md").write_text(
        f"# Phase {args.number}: {args.title}\n\n"
        f"**Weeks:** {args.start_week:03d}–{args.end_week:03d}\n\n"
        "## Phase overview\n\nDescribe the purpose and expected competencies.\n\n"
        "## Entry requirements\n\nDocument prerequisite knowledge.\n\n"
        "## Phase deliverables\n\nList required projects, assessments, and evidence.\n",
        encoding="utf-8",
    )

    for week in range(args.start_week, args.end_week + 1):
        week_dir = target / f"week-{week:03d}-topic-title"
        week_dir.mkdir()
        (week_dir / "README.md").write_text(
            f"# Week {week:03d}\n\nReplace `topic-title` with a concise kebab-case topic.\n\n"
            "## Learning objectives\n\n"
            "## Theory and notes\n\n"
            "## Exercises and labs\n\n"
            "## Independent assignment\n\n"
            "## Assessment and evidence\n\n"
            "## Retrospective\n",
            encoding="utf-8",
        )

    print(f"Created {target} with weeks {args.start_week:03d}–{args.end_week:03d}.")
    print("Rename each topic-title folder before committing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
