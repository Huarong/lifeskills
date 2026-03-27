#!/usr/bin/env python3
"""Initialize a repository-root long-novel project with standard templates."""

from __future__ import annotations

import argparse
import pathlib
import re

INVALID_CHARS = re.compile(r'[\\/:*?"<>|]+')
WHITESPACE = re.compile(r"\s+")

OUTLINE_TEMPLATE = """# 小说总纲

题目：{title}
题材：
目标篇幅：
一句话定位：

## 核心主题

## 主线冲突

## 阶段划分
- 第一阶段：
- 第二阶段：
- 第三阶段：

## 已确认的大事件
- 待补

## 待补充
- 待补
"""

CHARACTER_TEMPLATE = """# 角色志

## 核心角色

### 角色名
- 身份：
- 核心性格：
- 核心动机：
- 当前能力/层级：
- 当前关系网：
- 当前状态：
- 重大转折：

## 次要角色
### 角色名
- 作用：
- 当前状态：
"""

WORLD_TEMPLATE = """# 世界观

## 背景与时代

## 力量/技术体系

## 不可违背的规则
- 待补

## 势力与地理
- 待补

## 新增设定记录
- 待补
"""


def clean_name(name: str) -> str:
    cleaned = INVALID_CHARS.sub("_", name).strip()
    cleaned = WHITESPACE.sub("_", cleaned)
    cleaned = cleaned.strip("._")
    return cleaned or "untitled-long-novel"


def write_template(path: pathlib.Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize long novel structure in the repository root.")
    parser.add_argument("title", help="Novel title.")
    parser.add_argument("--root", default=".", help="Novel repository root. Defaults to the current directory.")
    args = parser.parse_args()

    root = pathlib.Path(args.root).expanduser()
    (root / "volumes").mkdir(parents=True, exist_ok=True)

    write_template(root / "01_总纲.txt", OUTLINE_TEMPLATE.format(title=args.title))
    write_template(root / "02_角色志.txt", CHARACTER_TEMPLATE)
    write_template(root / "03_世界观.txt", WORLD_TEMPLATE)

    print(f"Project Root: {root.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
