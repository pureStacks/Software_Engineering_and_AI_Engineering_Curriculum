#!/usr/bin/env python3
"""Generate a Markdown learning-progress report from the weekly CSV log."""
from __future__ import annotations

import sys
from pathlib import Path
from datetime import date

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import PROGRESS_RELATIVE_PATH, read_progress, repo_root

ROOT = repo_root()
OUTPUT = ROOT / "00-programme-management/progress/learning-report.md"


def main() -> int:
    rows = read_progress()
    total_hours = 0.0
    completed = in_progress = blocked = 0
    valid_rows = []

    for row in rows:
        try:
            hours = float(row.get("hours") or 0)
            week = int(row.get("week") or 0)
        except ValueError:
            continue
        if not 1 <= week <= 126:
            continue
        total_hours += hours
        status = row.get("status", "")
        completed += status == "completed"
        in_progress += status == "in-progress"
        blocked += status == "blocked"
        valid_rows.append((week, row, hours))

    valid_rows.sort(key=lambda item: item[0])
    lines = [
        "# Learning Progress Report",
        "",
        f"Generated: {date.today().isoformat()}",
        "",
        "## Summary",
        "",
        f"- Logged weeks: {len(valid_rows)}",
        f"- Completed weeks: {completed}",
        f"- In-progress weeks: {in_progress}",
        f"- Blocked weeks: {blocked}",
        f"- Logged learning hours: {total_hours:g}",
        f"- Core programme hours: 3,120",
        f"- Logged hours as a share of planned core hours: {total_hours / 3120 * 100:.1f}%",
        "",
        "## Weekly records",
        "",
        "| Week | Phase | Status | Hours | Completed on | Notes |",
        "|---:|---|---|---:|---|---|",
    ]
    for week, row, hours in valid_rows:
        notes = (row.get("notes") or "").replace("|", "\\|").replace("\n", " ")
        lines.append(
            f"| {week:03d} | {row.get('phase','')} | {row.get('status','')} | "
            f"{hours:g} | {row.get('completed_on','')} | {notes} |"
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated report: {OUTPUT.relative_to(ROOT)}")
    print("This report reflects only records entered in the weekly CSV log.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
