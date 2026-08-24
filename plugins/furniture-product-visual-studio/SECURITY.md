# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.0   | :white_check_mark: |

## Reporting a Vulnerability

如发现本 skill 存在安全漏洞，请按以下流程报告：

1. **不要**通过公开 Issue 提交漏洞细节；
2. 通过邮件联系维护者：`[email protected]`
3. 在邮件中附上：
   - 漏洞描述与潜在影响
   - 复现步骤或 PoC
   - 受影响的版本（1.0.0）
4. 我们承诺：
   - 48 小时内确认收到；
   - 严重漏洞 7 天内修复并发布补丁版本；
   - 公开致谢（经报告者同意）。

## 安全审计范围

本 skill 的安全审计涵盖：

- `scripts/dispatch.py`：纯 Python 命令分发器，无网络、无文件写入（仅 stdin/stdout）
- `scripts/preflight_check.py`：纯 Python 自检提示器，无网络、无文件写入
- `references/` 与 `SKILL.md`：纯 Markdown 文档，不执行代码
- `assets/`：可选放置用户提供的素材，**不**包含任何执行型资产

## 已知安全特性

- ✅ 不收集用户上传图片
- ✅ 不发起网络请求
- ✅ 不修改用户文件系统
- ✅ 不安装系统级依赖
- ✅ 不执行用户输入作为代码
- ✅ 渲染输出由调用方通过 `nano-banana-pro` / `openai-image-gen` 等受信任工具完成
