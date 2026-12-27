#!/usr/bin/env python3
"""Create a local Python virtual environment without installing dependencies."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", default=".venv", help="Environment path (default: .venv)")
    parser.add_argument("--force", action="store_true",
                        help="Recreate only if the target exists and is empty; never delete files")
    args = parser.parse_args()

    target = (ROOT / args.path).resolve()
    if target.exists():
        if not target.is_dir():
            print(f"ERROR: target exists and is not a directory: {target}")
            return 1
        if any(target.iterdir()):
            print(f"ERROR: refusing to modify non-empty directory: {target}")
            print("Choose another --path. The --force option does not delete existing data.")
            return 1
        if not args.force:
            print(f"Environment directory already exists and is empty: {target}")
            print("Re-run with --force to initialise it.")
            return 1

    try:
        subprocess.run([sys.executable, "-m", "venv", str(target)], check=True)
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: could not create virtual environment: {exc}")
        return 1

    if sys.platform == "win32":
        activate = target / "Scripts" / "activate"
    else:
        activate = target / "bin" / "activate"
    print(f"Created virtual environment: {target}")
    print(f"Activation script: {activate}")
    print("No packages were installed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
