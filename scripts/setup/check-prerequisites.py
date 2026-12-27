#!/usr/bin/env python3
"""Report the availability of recommended development tools."""
from __future__ import annotations

import platform
import shutil
import subprocess
import sys

TOOLS = {
    "git": ["git", "--version"],
    "python": [sys.executable, "--version"],
    "node": ["node", "--version"],
    "npm": ["npm", "--version"],
    "docker": ["docker", "--version"],
    "code": ["code", "--version"],
}


def main() -> int:
    print("The Structured Path — prerequisite check")
    print(f"Operating system: {platform.platform()}")
    print(f"Python executable: {sys.executable}")
    print()
    missing_recommended = []

    for name, command in TOOLS.items():
        executable = shutil.which(command[0])
        if not executable:
            print(f"[NOT FOUND] {name}: not installed or not on PATH")
            if name in {"git", "python"}:
                missing_recommended.append(name)
            continue
        try:
            result = subprocess.run(
                command, capture_output=True, text=True, timeout=10, check=False
            )
            version = (result.stdout or result.stderr).strip().splitlines()
            detail = version[0] if version else "available"
            print(f"[FOUND]     {name}: {detail}")
        except (OSError, subprocess.TimeoutExpired) as exc:
            print(f"[WARNING]   {name}: found, but version check failed: {exc}")

    print("\nNode.js, npm, Docker and VS Code are recommended for relevant phases,")
    print("but are not required to run these Python maintenance scripts.")
    if missing_recommended:
        print(f"\nInstall or configure required tools: {', '.join(missing_recommended)}")
        return 1
    print("\nCore prerequisites are available.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
