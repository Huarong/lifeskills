#!/usr/bin/env python3
"""Add a chapter directory and optional section files to a volume."""

from __future__ import annotations

import argparse
import pathlib
import re

INVALID_CHARS = re.compile(r'[\\/:*?"<>|]+')
WHITESPACE = re.compile(r"\s+")

SECTION_TEMPLATE = """第{section_number:02d}节 {section_title}

正文……
"""

CHAPTER_SUMMARY_TEMPLATE = """# 第{chapter_number:03d}章 {chapter_title}

## 分节列表
{section_lines}

## 汇总正文

仅在用户明确要求整章汇总稿时生成，可把本章分节正文按顺序整合到这里。
"""


def clean_name(name: str) -> str:
    cleaned = INVALID_CHARS.sub("_", name).strip()
    cleaned = WHITESPACE.sub("_", cleaned)
    cleaned = cleaned.strip("._")
    return cleaned or "untitled-chapter"


def write_template(path: pathlib.Path, content: str) -> None:
    if path.exists():
        raise FileExistsError(f"Path already exists: {path}")
    path.write_text(content, encoding="utf-8")


def resolve_volume_dir(root: pathlib.Path, volume_ref: str) -> pathlib.Path | None:
    ref_path = pathlib.Path(volume_ref).expanduser()
    if ref_path.is_dir():
        return ref_path

    volumes_dir = root / "volumes"
    direct_match = volumes_dir / volume_ref
    if direct_match.is_dir():
        return direct_match

    if volume_ref.isdigit():
        matches = sorted(volumes_dir.glob(f"vol{int(volume_ref):02d}_*"))
        if len(matches) == 1:
            return matches[0]

    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Add a chapter directory to a volume.")
    parser.add_argument("volume_ref", help="Volume directory path, volume directory name, or volume number.")
    parser.add_argument("chapter_number", type=int, help="Chapter number, for example: 1")
    parser.add_argument("chapter_title", help="Chapter title.")
    parser.add_argument("--root", default=".", help="Novel repository root. Defaults to the current directory.")
    parser.add_argument("--sections", type=int, default=0, help="How many blank section files to create.")
    parser.add_argument(
        "--with-summary",
        action="store_true",
        help="Create 000_本章汇总.txt in the chapter directory.",
    )
    args = parser.parse_args()

    root = pathlib.Path(args.root).expanduser()
    volume_dir = resolve_volume_dir(root, args.volume_ref)
    if volume_dir is None:
        print(f"Error: Could not resolve volume '{args.volume_ref}' from root '{root}'.")
        return 1

    chapters_dir = volume_dir / "chapters"
    if not chapters_dir.is_dir():
        print(f"Error: Chapters directory '{chapters_dir}' does not exist.")
        return 1

    chapter_dir_name = f"chapter_{args.chapter_number:03d}_{clean_name(args.chapter_title)}"
    chapter_dir = chapters_dir / chapter_dir_name
    if chapter_dir.exists():
        print(f"Error: Chapter directory '{chapter_dir}' already exists.")
        return 1

    chapter_dir.mkdir(parents=True, exist_ok=False)

    section_lines = []
    for section_number in range(1, args.sections + 1):
        section_title = f"第{section_number:02d}节"
        section_filename = f"{section_number:02d}_{clean_name(section_title)}.txt"
        write_template(
            chapter_dir / section_filename,
            SECTION_TEMPLATE.format(
                section_number=section_number,
                section_title=section_title,
            ),
        )
        section_lines.append(f"- {section_number:02d}：")

    if args.with_summary:
        if not section_lines:
            section_lines.append("- 01：")
        write_template(
            chapter_dir / "000_本章汇总.txt",
            CHAPTER_SUMMARY_TEMPLATE.format(
                chapter_number=args.chapter_number,
                chapter_title=args.chapter_title,
                section_lines="\n".join(section_lines),
            ),
        )

    print(f"Successfully added chapter: {chapter_dir.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
