#!/usr/bin/env python3
"""Create a volume-based structure for long novel writing (1M+ words)."""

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
    return cleaned or "untitled-long-novel"

def ensure_file(path: pathlib.Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch(exist_ok=True)

def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize long novel structure.")
    parser.add_argument("title", help="Novel title.")
    parser.add_argument("--base-dir", default="output/novels", help="Base directory.")
    args = parser.parse_args()

    root = pathlib.Path(args.base_dir).expanduser() / clean_name(args.title)
    
    # Root level files
    ensure_file(root / "01_总纲.txt")
    ensure_file(root / "02_角色志.txt")
    ensure_file(root / "03_世界观.txt")
    
    print(f"Project Root: {root.resolve()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
