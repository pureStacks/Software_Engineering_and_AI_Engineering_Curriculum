"""Shared helpers for The Structured Path maintenance scripts."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path
from typing import Iterable

SCRIPT_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = SCRIPT_DIR if SCRIPT_DIR.name == "scripts" else SCRIPT_DIR.parent
REPO_ROOT = SCRIPTS_DIR.parent

PHASES = [
    (1, "01-cs-foundations", 1, 5),
    (2, "02-programming-and-cs", 6, 17),
    (3, "03-frontend-engineering", 18, 27),
    (4, "04-backend-and-database-engineering", 28, 38),
    (5, "05-professional-software-engineering", 39, 48),
    (6, "06-mathematics-for-ai", 49, 56),
    (7, "07-data-engineering-and-data-science", 57, 63),
    (8, "08-traditional-machine-learning", 64, 70),
    (9, "09-deep-learning-and-neural-networks", 71, 77),
    (10, "10-computer-vision", 78, 82),
    (11, "11-natural-language-processing", 83, 87),
    (12, "12-transformers-and-large-language-models", 88, 92),
    (13, "13-advanced-llm-engineering", 93, 97),
    (14, "14-rag-and-retrieval-systems", 98, 103),
    (15, "15-ai-agents-and-autonomous-systems", 104, 108),
    (16, "16-multimodal-ai", 109, 112),
    (17, "17-mlops-and-production-ml", 113, 117),
    (18, "18-ai-security-and-governance", 118, 121),
    (19, "19-cloud-and-distributed-ai", 122, 126),
]

WEEK_RE = re.compile(r"^week-(\d{3})-(.+)$", re.IGNORECASE)
PHASE_RE = re.compile(r"^(\d{2})-[a-z0-9][a-z0-9-]*$", re.IGNORECASE)
PROGRESS_RELATIVE_PATH = Path("00-programme-management/progress/weekly-log.csv")
PROGRESS_FIELDS = ["week", "phase", "status", "hours", "completed_on", "notes"]
VALID_STATUSES = {"not-started", "in-progress", "completed", "blocked"}


def repo_root() -> Path:
    """Return repository root, optionally overridden for testing."""
    return Path(__file__).resolve().parent.parent


def print_error(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)


def ensure_progress_log(path: Path | None = None) -> Path:
    target = path or (repo_root() / PROGRESS_RELATIVE_PATH)
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        with target.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=PROGRESS_FIELDS)
            writer.writeheader()
    return target


def read_progress(path: Path | None = None) -> list[dict[str, str]]:
    target = path or (repo_root() / PROGRESS_RELATIVE_PATH)
    if not target.exists():
        return []
    with target.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not set(PROGRESS_FIELDS).issubset(reader.fieldnames):
            raise ValueError(
                f"{target} must contain these columns: {', '.join(PROGRESS_FIELDS)}"
            )
        return list(reader)


def write_progress(rows: Iterable[dict[str, str]], path: Path | None = None) -> Path:
    target = ensure_progress_log(path)
    with target.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=PROGRESS_FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in PROGRESS_FIELDS})
    return target


def phase_for_week(week: int) -> str | None:
    for _, folder, start, end in PHASES:
        if start <= week <= end:
            return folder
    return None


def find_phase_directory(number: int, root: Path | None = None) -> Path | None:
    base = root or repo_root()
    matches = [
        path for path in base.iterdir()
        if path.is_dir() and path.name.startswith(f"{number:02d}-")
    ]
    return matches[0] if len(matches) == 1 else None
