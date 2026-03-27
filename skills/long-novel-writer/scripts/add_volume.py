#!/usr/bin/env python3
"""Add a new volume to a repository-root long-novel project."""

from __future__ import annotations

import argparse
import pathlib
import re

INVALID_CHARS = re.compile(r'[\\/:*?"<>|]+')
WHITESPACE = re.compile(r"\s+")

VOLUME_OUTLINE_TEMPLATE = """# 第{volume_number:02d}卷：{volume_title}

## 本卷目标

## 与总纲的对应阶段

## 本卷核心冲突

## 章节规划

### 第001章 章名
- 章节目标：
- 情节单元：
  - Unit 1：
  - Unit 2：
- 微观设计：
- 描写点：
- 关键对白：
- 与后文衔接：

## 本卷待补充
- 待补
"""

VOLUME_SUMMARY_TEMPLATE = """# 第{volume_number:02d}卷总结

## 已完成章节

- 暂无

## 单章记录格式

### 第NNN章 章名
- 核心情节：
- 埋下的伏笔：
- 回收的伏笔：
- 角色状态变化：
- 世界观/规则新增：
- 章节结束状态：

## 当前卷整体状态
- 当前时间线：
- 当前地点：
- 当前主要冲突：
- 当前待回收线索：
"""


def clean_name(name: str) -> str:
    cleaned = INVALID_CHARS.sub("_", name).strip()
    cleaned = WHITESPACE.sub("_", cleaned)
    cleaned = cleaned.strip("._")
    return cleaned or "untitled-volume"


def write_template(path: pathlib.Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise FileExistsError(f"Path already exists: {path}")
    path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Add a new volume to the current long novel repository.")
    parser.add_argument("volume_number", type=int, help="Volume number, for example: 1")
    parser.add_argument("volume_title", help="Volume title.")
    parser.add_argument("--root", default=".", help="Novel repository root. Defaults to the current directory.")
    args = parser.parse_args()

    root = pathlib.Path(args.root).expanduser()
    if not root.is_dir():
        print(f"Error: Novel project directory '{root}' does not exist.")
        return 1

    if not (root / "01_总纲.txt").exists():
        print(f"Error: '{root}' is not a standard long novel project (missing 01_总纲.txt).")
        return 1

    volume_dir_name = f"vol{args.volume_number:02d}_{clean_name(args.volume_title)}"
    vol_dir = root / "volumes" / volume_dir_name
    if vol_dir.exists():
        print(f"Error: Volume directory '{vol_dir}' already exists.")
        return 1

    (vol_dir / "chapters").mkdir(parents=True, exist_ok=True)
    write_template(
        vol_dir / "01_卷大纲.txt",
        VOLUME_OUTLINE_TEMPLATE.format(
            volume_number=args.volume_number,
            volume_title=args.volume_title,
        ),
    )
    write_template(
        vol_dir / "02_卷总结.txt",
        VOLUME_SUMMARY_TEMPLATE.format(volume_number=args.volume_number),
    )

    print(f"Successfully added volume: {vol_dir.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
