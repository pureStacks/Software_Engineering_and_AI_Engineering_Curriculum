#!/usr/bin/env python3
"""Summarize learning hours recorded in the weekly progress CSV."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import read_progress


def main() -> int:
    rows = read_progress()
    total = 0.0
    by_status = {}
    for row in rows:
        try:
            hours = float(row.get("hours") or 0)
        except ValueError:
            print(f"WARNING: ignoring invalid hours for week {row.get('week')}")
            continue
        if hours < 0:
            print(f"WARNING: ignoring negative hours for week {row.get('week')}")
            continue
        total += hours
        status = row.get("status") or "unspecified"
        by_status[status] = by_status.get(status, 0.0) + hours

    print(f"Recorded learning hours: {total:g}")
    print(f"Share of 3,120 planned core hours: {total / 3120 * 100:.1f}%")
    print("\nHours by status:")
    for status, hours in sorted(by_status.items()):
        print(f"  {status}: {hours:g}")
    print("\nOnly hours explicitly entered in weekly-log.csv are counted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
