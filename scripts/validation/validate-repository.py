#!/usr/bin/env python3
"""Check required top-level repository files and directories."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]

REQUIRED_FILES = [
    "README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
    "LICENSE", ".gitignore", ".editorconfig", ".gitattributes",
    ".markdownlint.json",
]
REQUIRED_DIRS = [
    ".github", ".vscode", "scripts",
    "00-programme-management", "90-shared-resources",
    "91-assessment-library", "92-engineering-playbook",
    "93-ai-usage-and-learning-logs", "94-project-experimentation",
    "95-templates", "96-notes-and-revision", "elective-mobile-engineering",
]


def main() -> int:
    missing = []
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            missing.append(relative)
    for relative in REQUIRED_DIRS:
        if not (ROOT / relative).is_dir():
            missing.append(relative + "/")

    if missing:
        print("Repository foundation validation FAILED.")
        for item in missing:
            print(f"  MISSING: {item}")
        return 1

    print("Repository foundation validation PASSED.")
    print(f"Checked {len(REQUIRED_FILES)} files and {len(REQUIRED_DIRS)} directories.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
