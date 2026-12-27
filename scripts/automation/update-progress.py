#!/usr/bin/env python3
"""Add or update one core-week record in the programme progress CSV."""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import (
    VALID_STATUSES, ensure_progress_log, phase_for_week,
    read_progress, write_progress,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--week", type=int, required=True)
    parser.add_argument("--status", choices=sorted(VALID_STATUSES), required=True)
    parser.add_argument("--hours", type=float, required=True)
    parser.add_argument("--date", default=date.today().isoformat(), help="YYYY-MM-DD")
    parser.add_argument("--notes", default="")
    args = parser.parse_args()

    if not 1 <= args.week <= 126:
        parser.error("Week must be 1–126. Record Phase 20/Capstone III separately.")
    if args.hours < 0 or args.hours > 24:
        parser.error("Hours must be between 0 and 24 for a single weekly record.")
    try:
        date.fromisoformat(args.date)
    except ValueError:
        parser.error("--date must use YYYY-MM-DD format.")

    log = ensure_progress_log()
    rows = read_progress(log)
    updated = {
        "week": str(args.week),
        "phase": phase_for_week(args.week) or "",
        "status": args.status,
        "hours": f"{args.hours:g}",
        "completed_on": args.date if args.status == "completed" else "",
        "notes": args.notes,
    }

    replaced = False
    output = []
    for row in rows:
        if row.get("week", "").isdigit() and int(row["week"]) == args.week:
            output.append(updated)
            replaced = True
        else:
            output.append(row)
    if not replaced:
        output.append(updated)

    output.sort(key=lambda row: int(row.get("week") or 0))
    write_progress(output, log)
    action = "Updated" if replaced else "Added"
    print(f"{action} Week {args.week:03d} in {log.relative_to(log.parents[2])}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
