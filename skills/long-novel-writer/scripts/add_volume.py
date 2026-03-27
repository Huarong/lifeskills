#!/usr/bin/env python3
"""Add a new volume to an existing long novel project."""

from __future__ import annotations
import argparse
import pathlib
import re

INVALID_CHARS = re.compile(r'[\\/:*?"<>|]+')
WHITESPACE = re.compile(r"\s+")

def clean_name(name: str) -> str:
    cleaned = INVALID_CHARS.sub("_", name).strip()
    cleaned = WHITESPACE.sub("_", cleaned)
    cleaned = cleaned.strip("._")
    return cleaned or "untitled-volume"

def ensure_file(path: pathlib.Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch(exist_ok=True)

def main() -> int:
    parser = argparse.ArgumentParser(description="Add a new volume to an existing long novel project.")
    parser.add_argument("novel_dir", help="The root directory of the long novel project.")
    parser.add_argument("vol_name", help="Name for the new volume (e.g., 'vol2_第二卷').")
    args = parser.parse_args()

    root = pathlib.Path(args.novel_dir).expanduser()
    if not root.is_dir():
        print(f"Error: Novel project directory '{root}' does not exist.")
        return 1
    
    # Check if this is a long novel project
    if not (root / "01_总纲.txt").exists():
        print(f"Warning: This doesn't look like a standard long novel project (missing 01_总纲.txt). Proceeding anyway.")

    vol_dir = root / "volumes" / clean_name(args.vol_name)
    if vol_dir.exists():
        print(f"Error: Volume directory '{vol_dir}' already exists.")
        return 1

    ensure_file(vol_dir / "01_卷大纲.txt")
    ensure_file(vol_dir / "02_卷总结.txt")
    (vol_dir / "chapters").mkdir(parents=True, exist_ok=True)

    print(f"Successfully added volume: {vol_dir.resolve()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
