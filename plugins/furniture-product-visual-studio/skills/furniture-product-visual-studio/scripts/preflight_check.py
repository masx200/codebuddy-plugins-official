#!/usr/bin/env python3
"""
preflight_check.py — 出图前自检提示器

用途：
  在执行任何渲染/出图前，按 SKILL.md 的「Pre-Render Checklist」
  与 references/product-anatomy-checklist.md 的展开条目，
  强制逐项提醒，避免遗漏结构件。

使用：
  python3.11 preflight_check.py --category sofa
  python3.11 preflight_check.py --category universal
  python3.11 preflight_check.py --category full

注意：
  - 这是一份"提醒脚本"，并非真正的勾选判定。
  - 主代理需要在每轮出图前手动调用并对照结果。
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

CHECKLISTS: dict[str, list[tuple[str, str]]] = {
    "universal": [
        ("造型", "造型与原图一致"),
        ("比例", "长:高:深 比例未变"),
        ("模块数量", "座位/抽屉/层板数量未变"),
        ("左右方向", "LAF/RAF 方向正确"),
        ("主脚板", "主脚板材质形状未变"),
        ("末端小脚板", "末端小脚板齐备（避免漂浮）"),
        ("功能状态", "开启/关闭状态与原图一致"),
        ("色板/标签", "对色色板保留判断；标签/纸张/水印默认删除"),
        ("文字/Logo", "无文字、Logo、水印、二维码"),
        ("Master Color", "皮色沿用 Master（容差 H±2°/V±3%/S±3%）"),
    ],
    "sofa": [
        ("模块组合", "单椅/双位/三位/贵妃/转角模块组合正确"),
        ("功能位数量", "电动位、手动位数量与原图一致"),
        ("电动头枕", "分割线位置、伸展状态正确"),
        ("控制按键", "按键图标、USB 数量与位置正确"),
        ("杯架", "位置、数量、是否带盖正确"),
        ("储物扶手", "开合状态、内部隔板正确"),
        ("座包", "前凸饱满度、压痕、分缝正确"),
        ("背包", "高度、弧度、绗缝、绣字正确"),
        ("扶手", "宽度、高度、卷边/收纳正确"),
        ("抱枕", "数量、形状、方向正确"),
        ("车缝线", "单针/双针/压线/撞色样式正确"),
        ("装饰扣", "铜钉/布扣位置正确"),
        ("脚板", "主脚板 + 末端小脚板齐备，接触阴影自然"),
        ("皮纹", "粒面/磨砂/荔枝纹方向正确"),
    ],
    "bed": [
        ("床屏", "高度、造型、分缝、铆钉正确"),
        ("床垫", "厚度、床褥/床笠/床裙状态正确"),
        ("床架", "排骨架、储物抽屉、脚踏位正确"),
        ("床头柜", "高度、位置、是否与床齐平"),
    ],
    "table": [
        ("桌面", "形状、收边、厚度、木纹方向"),
        ("桌腿", "数量、形状、连接五金"),
        ("抽屉", "数量、分隔、内部绒布、把手"),
    ],
    "cabinet": [
        ("门板", "开合状态、玻璃/木、把手"),
        ("抽屉", "数量、分隔、滑轨"),
        ("层板", "数量、可调节孔位"),
        ("背板", "通气孔、装饰缝"),
    ],
}


def print_section(title: str, items: list[tuple[str, str]]) -> None:
    print(f"\n## {title}\n")
    for idx, (name, desc) in enumerate(items, 1):
        print(f"  [{idx:>2}] ☐ {name}：{desc}")
    print()


def run(category: str) -> int:
    if category == "full":
        print("# Pre-Render Checklist · FULL\n")
        print_section("通用项 · Universal (any furniture)", CHECKLISTS["universal"])
        for cat in ("sofa", "bed", "table", "cabinet"):
            print_section(f"{cat.upper()} 类专项", CHECKLISTS[cat])
        return 0

    if category not in CHECKLISTS:
        print(f"未知类别 {category}。可选：{list(CHECKLISTS.keys()) + ['full']}")
        return 1

    print(f"# Pre-Render Checklist · {category.upper()}\n")
    print_section(f"{category.upper()} 自检项", CHECKLISTS[category])
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="出图前自检提示器")
    parser.add_argument(
        "--category",
        default="universal",
        choices=list(CHECKLISTS.keys()) + ["full"],
        help="自检类别，默认 universal；full = 全部输出",
    )
    args = parser.parse_args()
    return run(args.category)


if __name__ == "__main__":
    sys.exit(main())
