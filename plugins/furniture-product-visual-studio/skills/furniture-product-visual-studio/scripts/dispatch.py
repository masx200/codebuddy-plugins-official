#!/usr/bin/env python3
"""
dispatch.py — 家具产品视觉工作室的口令分发器

用途：
  在执行任务 ①/②/③/④ 之前，自动从用户输入中识别口令 1/2/3/4，
  并加载对应的任务参考文档 + 通用规则文档 + 协作文档。

使用：
  python3.11 dispatch.py <command> <image_count>
  python3.11 dispatch.py --list

注意：
  - 真正的渲染由主代理执行；本脚本只做"路由 + 文档加载提示"。
  - 真正的图像产出依赖于 nano-banana-pro / openai-image-gen /
    其他图像生成工具；本脚本只锁定任务类型。
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
REFERENCES = SKILL_ROOT / "references"

TASK_MAP: dict[str, dict[str, str]] = {
    "1": {
        "name": "产品白底图",
        "task_doc": "task-1-white-background.md",
        "style_doc": "style-white-background.md",
        "output": "8K 纯白底广告级产品图（PNG/JPG）",
        "tools_hint": "nano-banana-pro / openai-image-gen",
    },
    "2": {
        "name": "杂志场景图",
        "task_doc": "task-2-magazine-scene.md",
        "style_doc": "style-magazine-scene.md",
        "output": "8K 杂志级室内场景图（PNG/JPG）",
        "tools_hint": "nano-banana-pro / openai-image-gen",
    },
    "3": {
        "name": "产品设计渲染",
        "task_doc": "task-3-design-render.md",
        "style_doc": "style-design-render.md",
        "output": "8K 纯白底设计渲染图（PNG/JPG）",
        "tools_hint": "nano-banana-pro / openai-image-gen",
    },
    "4": {
        "name": "产品印刷线稿",
        "task_doc": "task-4-print-lineart.md",
        "style_doc": "style-print-lineart.md",
        "output": "SVG（可编辑）+ 印刷 PDF（纯黑单色）+ PNG 预览",
        "tools_hint": "post-processing（矢量路径化）",
    },
}

COMMON_DOCS = [
    "master-color-reference.md",
    "product-anatomy-checklist.md",
    "multi-image-role-protocol.md",
]


def list_tasks() -> None:
    print("Furniture Product Visual Studio — 快捷口令分发表\n")
    print(f"{'口令':<6}{'任务':<20}{'输出':<60}")
    print("-" * 86)
    for code, info in TASK_MAP.items():
        print(f"{code:<6}{info['name']:<18}{info['output']:<60}")
    print("\n通用协作文档：")
    for doc in COMMON_DOCS:
        print(f"  - references/{doc}")


def dispatch(command: str, image_count: int = 1) -> dict:
    """
    根据口令返回任务元数据。

    Parameters
    ----------
    command : str
        用户输入的口令，仅取首个非空字符；若为 "1"/"2"/"3"/"4" 则识别。
    image_count : int
        本轮上传的图片数量。仅用于协议提示，命令本身不据此推断任务。

    Returns
    -------
    dict
        包含任务名、参考文档、通用协作文档、提示信息。
    """
    code = (command or "").strip()
    if code not in TASK_MAP:
        return {
            "ok": False,
            "message": f"未识别的口令「{command}」。支持 1/2/3/4；输入 --list 查看全部任务。",
        }

    info = TASK_MAP[code]
    return {
        "ok": True,
        "command": code,
        "task_name": info["name"],
        "task_doc": f"references/{info['task_doc']}",
        "style_doc": f"references/{info['style_doc']}",
        "common_docs": [f"references/{doc}" for doc in COMMON_DOCS],
        "output": info["output"],
        "tools_hint": info["tools_hint"],
        "image_count": image_count,
        "checklist": "出图前必须勾选 SKILL.md 中的通用规则表 + Product Anatomy Checklist。",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="家具产品视觉工作室 — 口令分发器")
    parser.add_argument("command", nargs="?", help="数字口令 1/2/3/4，或 list")
    parser.add_argument("--count", type=int, default=1, help="本轮上传的图片数量")
    args = parser.parse_args()

    if not args.command or args.command == "list":
        list_tasks()
        return 0

    result = dispatch(args.command, args.count)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
