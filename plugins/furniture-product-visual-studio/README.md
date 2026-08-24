# Furniture Product Visual Studio · 家具产品视觉工作室

> 一支随叫随到的「专属家具产品视觉团队」：当用户上传家具图片并输入 `1 / 2 / 3 / 4`，自动触发白底图、杂志场景图、设计渲染、印刷线稿四大高频任务。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![CodeBuddy Plugin](https://img.shields.io/badge/CodeBuddy-Plugin-2ea44f)](https://cnb.cool/codebuddy/marketplace)
[![Skill Version](https://img.shields.io/badge/Skill-1.0.0-blueviolet)](#changelog)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#-贡献指南)

---

## 这是什么？

**Furniture Product Visual Studio** 是一款面向家具/家居电商、产品策划、设计师与品控团队的 **CodeBuddy Skill 插件**。它把「拍白底图 / 做场景图 / 改设计 / 出线稿」四件最常做的事变成 4 个数字口令，模型接到口令立即按规范出图，不再需要重复说明。

由四个角色协作：

- 📸 **顶级家具摄影师** — 棚拍用光、相机质感、构图、景深
- 🧭 **产品策划师** — 用户意图解读、多图角色分配
- 🪑 **家具设计师** — 面料、结构、压线、功能件判断
- ✏️ **专业印刷线稿设计师** — 矢量线稿交付、线宽层级、印刷适配

## 四个任务 · 一个口令

| 口令 | 任务 | 输出 |
|---|---|---|
| **1** | 产品白底图 | 8K 纯白底广告级产品图（PNG/JPG） |
| **2** | 杂志场景图 | 8K 杂志级室内场景图（PNG/JPG） |
| **3** | 产品设计渲染 | 8K 纯白底设计渲染图（PNG/JPG） |
| **4** | 产品印刷线稿 | SVG（可编辑）+ 印刷 PDF（纯黑单色）+ PNG 预览 |

## 七条通用规则（铁律）

1. **产品主体锁定** — 当轮图片是唯一主体，不混用上一轮产品
2. **最小变更** — 只改用户明确要求的内容，比例/方向/脚板/功能件不动
3. **出图前自检** — 逐项核对产品组合、LAF/RAF、功能位、脚板、电动头枕、缝线
4. **Master Color 协议** — 皮色锁定在首张确认图，色相 ±2°/明度 ±3%/饱和度 ±3%
5. **对色色板处理** — 默认保留；纸张/标签/水印默认删除
6. **多图角色** — 严格按用户标注使用（产品 vs 面料/颜色/结构/场景参考）
7. **不凭空添加** — 不加文字、Logo、水印、虚构结构；歧义先问

完整规范见 [`skills/furniture-product-visual-studio/SKILL.md`](skills/furniture-product-visual-studio/SKILL.md)。

## 安装

### 通过 CodeBuddy Marketplace（推荐）

```bash
# 1. 添加本仓库为 marketplace
/plugin marketplace add YueShangYunJie/-Furniture-Product-Visual-Studio-

# 2. 安装 plugin
/plugin install furniture-product-visual-studio@furniture-product-visual-studio
```

### 通过 CodeBuddy 内置官方市场

直接在 CodeBuddy 的 `/plugin` 界面搜索 `furniture-product-visual-studio`，点击安装即可。

### 本地开发模式

```bash
git clone https://github.com/YueShangYunJie/-Furniture-Product-Visual-Studio-.git
cd furniture-product-visual-studio

# 本地添加 marketplace
/plugin marketplace add .

# 安装
/plugin install furniture-product-visual-studio@furniture-product-visual-studio
```

## 使用示例

### 任务 ①：产品白底图

```
[上传一张家具产品原图]
1
```

模型自动按 Hasselblad X2D II 100C + XCD 35-100mm 棚拍质感出 8K 纯白底图。

### 任务 ②：杂志场景图

```
[上传一张家具产品原图]
2
```

模型根据产品特征自动判断美式 / 现代美式 / 北欧极简风，输出杂志级室内场景。

### 任务 ③：产品设计渲染（换面料）

```
[图1：产品原图]
[图2：浅灰科技布面料参考]
3
```

模型按"图1产品 + 图2面料"的角色分配，只改皮料纹理、颜色、绒感，其余锁死。

### 任务 ④：产品印刷线稿

```
[上传一张产品原图]
4
```

模型输出 SVG（可编辑）+ 印刷 PDF（纯黑单色）+ PNG 预览三件套，可直接用于纸箱唛头与说明书排版。

## 仓库结构

```
furniture-product-visual-studio/
├── .codebuddy-plugin/
│   ├── plugin.json          # 插件清单（CodeBuddy 官方规范）
│   └── marketplace.json     # marketplace 清单
├── skills/
│   └── furniture-product-visual-studio/
│       ├── SKILL.md                              # 主文档（含 frontmatter）
│       ├── references/
│       │   ├── master-color-reference.md         # 皮色一致性协议
│       │   ├── product-anatomy-checklist.md      # 结构自检表
│       │   ├── multi-image-role-protocol.md      # 多图角色分配
│       │   ├── task-1-white-background.md        # 任务①详细参考
│       │   ├── task-2-magazine-scene.md          # 任务②详细参考
│       │   ├── task-3-design-render.md           # 任务③详细参考
│       │   ├── task-4-print-lineart.md           # 任务④详细参考
│       │   ├── style-white-background.md         # 白底图风格库
│       │   ├── style-magazine-scene.md           # 场景图风格库
│       │   ├── style-design-render.md            # 设计渲染风格库
│       │   └── style-print-lineart.md            # 线稿风格库
│       ├── scripts/
│       │   ├── dispatch.py                       # 1/2/3/4 口令分发器
│       │   └── preflight_check.py                # 出图前自检
│       └── assets/
│           └── README.md                         # 资源目录说明
├── LICENSE                                        # MIT
├── CHANGELOG.md                                   # 变更日志
├── SECURITY.md                                    # 安全策略
└── README.md                                      # 本文件
```

## 配套工具

本 skill 自身不直接执行图像生成，而是通过模型调用 CodeBuddy 现有的图像生成工具：

| 工具 | 用途 |
|---|---|
| `nano-banana-pro` | 8K 摄影级图像生成（推荐） |
| `openai-image-gen` | OpenAI 图像生成 API |
| `humanizer` | 自然语言润色（交付说明用） |

任务 ④（线稿）的后处理（如 SVG 路径化、PDF 导出）由 CodeBuddy 自身完成或由 PostToolUse hook 调度外部脚本。

## 适用人群

- 🛋️ 家具/家居电商团队的视觉设计师与产品运营
- 🏭 家具制造商的电商与营销岗
- 🎨 室内设计师与软装陈设顾问
- 📦 包装与说明书设计人员
- 🤖 任何用 CodeBuddy 处理家具图片的 AI 代理

## 贡献指南

欢迎 PR！建议流程：

1. Fork 本仓 → 新建 feature 分支
2. 修改 `skills/furniture-product-visual-studio/` 下的文档与脚本
3. 在 `CHANGELOG.md` 中按 [Keep a Changelog](https://keepachangelog.com) 记录变更
4. 提交 PR 并描述改动与影响
5. Maintainer Review → 合并

提交前请：

- [ ] 运行 `python3.11 skills/furniture-product-visual-studio/scripts/dispatch.py list` 验证脚本正常
- [ ] 运行 `python3.11 skills/furniture-product-visual-studio/scripts/preflight_check.py --category full` 验证自检项完整
- [ ] 确认新增/修改的引用文件路径在 SKILL.md 中正确

## 安全

详见 [SECURITY.md](SECURITY.md)。如发现漏洞，请邮件联系（不要在公开 Issue 提交细节）。

## 许可

[MIT](LICENSE) © 2024 Furniture Product Visual Studio

## 致谢

- [Hasselblad X2D II 100C](https://www.hasselblad.com/) — 摄影质感参考
- [Vogue Living](https://www.vogue.com/vogue-living) / [Architectural Digest](https://www.architecturaldigest.com/) — 杂志场景参考
- 全部开源 SKILL.md 工具的开发者
