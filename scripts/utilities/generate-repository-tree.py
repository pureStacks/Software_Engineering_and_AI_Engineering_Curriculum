#!/usr/bin/env python3
"""Generate a text directory tree, excluding noisy and generated directories."""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IGNORED = {
    ".git", ".venv", "venv", "__pycache__", ".pytest_cache",
    "node_modules", ".mypy_cache", ".ruff_cache", "dist", "build",
}


def render_tree(root: Path, max_depth: int | None) -> str:
    lines = [root.name + "/"]

    def walk(directory: Path, prefix: str, depth: int) -> None:
        if max_depth is not None and depth >= max_depth:
            return
        try:
            children = sorted(
                (p for p in directory.iterdir() if p.name not in IGNORED),
                key=lambda p: (not p.is_dir(), p.name.lower()),
            )
        except PermissionError:
            lines.append(prefix + "└── [permission denied]")
            return

        for index, child in enumerate(children):
            last = index == len(children) - 1
            connector = "└── " if last else "├── "
            suffix = "/" if child.is_dir() else ""
            lines.append(prefix + connector + child.name + suffix)
            if child.is_dir():
                extension = "    " if last else "│   "
                walk(child, prefix + extension, depth + 1)

    walk(root, "", 0)
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="REPOSITORY_TREE.txt",
                        help="Output path relative to repository root unless absolute")
    parser.add_argument("--max-depth", type=int, default=None)
    args = parser.parse_args()

    if args.max_depth is not None and args.max_depth < 0:
        parser.error("--max-depth cannot be negative")

    output = Path(args.output)
    if not output.is_absolute():
        output = ROOT / output
    if output.resolve() == ROOT.resolve():
        parser.error("Output path cannot be the repository root directory.")

    tree = render_tree(ROOT, args.max_depth)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(tree, encoding="utf-8")
    print(f"Repository tree written to: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
