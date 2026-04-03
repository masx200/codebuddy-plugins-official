---
name: wedata-quickstart
description: "Guide the user through WeData agent local development setup — from prerequisite checks to first successful startup. Trigger when the user wants to set up, configure, start, run, or launch the agent locally; when they just cloned the repo and ask 'what next' or 'how do I run this'; when they mention .env.local, AK/SK, credentials, or 密钥 configuration; or when they hit startup/configuration errors. Keywords: 'quickstart', '启动', '运行', '跑起来', '环境配置', '本地开发', '怎么跑', '跑不起来'. If the user already has a working environment and just wants to generate tools or query data, let wedata-local-mcp-example handle it instead. When in doubt, use this skill."
---

# WeData Quickstart

This skill is for the **WeData** template only.

## What this skill does

Use this skill to help the user complete the **minimum local setup** for the WeData agent:

1. Check whether the local machine has the required runtime tools
2. Create `.env.local` from `.env.local.example` if needed
3. Guide the user to manually obtain Tencent Cloud AK/SK
4. Tell the user exactly which fields in `.env.local` must be filled
5. Optionally install Python dependencies early to expose environment issues before running `start.sh`

## Prerequisites

The user should have:

- **Python 3.10+**
- **pip**

## AI execution instructions

When this skill is used, follow these steps in order.

### Step 1: Check local runtime prerequisites

Run these checks first:

```bash
python3 --version
pip --version
```

If `python3` is missing or the version is below 3.10, pause here — dependency installation will fail without it, so help the user install Python 3.10+ first.

If `pip` is missing, pause here as well — help the user install pip before continuing.

Suggested installation guidance for macOS:

```bash
brew install python
python3 --version
pip --version
```

Note: This install command is for macOS. For Windows, please visit the official Python documentation/site, make sure Python is added to PATH during installation, then verify with:

```bash
python --version
pip --version
```

If Python and pip are already available, continue.

### Step 2: Create `.env.local`

Check whether `.env.local` already exists in the project root.

- If it already exists, do **not** overwrite it
- If it does not exist, create it from `.env.local.example`

```bash
cp .env.local.example .env.local
```

### Step 3: Explain how local mode works

Tell the user:

- `.env.local` is the local development configuration file
- when `.env.local` exists, the app runs in **local mode**
- `.env.local` is ignored by git and should not be committed

### Step 4: Guide the user to obtain Tencent Cloud credentials

Tell the user to manually create credentials in Tencent Cloud Console:

- API key console: `https://console.cloud.tencent.com/cam/capi`
- create a new key pair and obtain:
  - `SecretId`
  - `SecretKey`

Also remind the user:
- use the **least-privilege** principle
- prefer a dedicated sub-account instead of a personal root account key

### Step 5: Tell the user what must be filled in `.env.local`

**Before presenting the field status, read the actual `.env.local` file** — showing assumed or stale values would confuse the user and undermine the checklist's credibility.

Read the current `.env.local` file and check each required field. A field is considered **unfilled** if:
- it is missing entirely
- its value is empty (e.g. `LOCAL_SECRET_ID=`)
- its value is still a placeholder (e.g. contains `<your`, `your_`, `xxx`, `TODO`, or is the same as in `.env.local.example`)

For each required field, display a status icon:
- ❌ **unfilled** — the user MUST fill this before starting
- ✅ **already filled** — no action needed

Present the required fields like this:

> 🔧 **关键配置信息**
>
> 在启动前，您需要手动配置以下信息到 `.env.local` 文件中：
>
> **必需配置：**
>
> 1. **腾讯云 AK/SK：**
>    - {❌ or ✅} `LOCAL_SECRET_ID`：腾讯云 SecretId
>    - {❌ or ✅} `LOCAL_SECRET_KEY`：腾讯云 SecretKey
>
> 2. **WeData 平台信息：**
>    - {❌ or ✅} `WEDATA_WORKSPACE_ID`：从 WeData 控制台获取工作空间ID
>    - {❌ or ✅} `WEDATA_APP_KEY`：从 WeData 应用管理获取App Key
>
> 3. **LLM 推理端点：**
>    - {❌ or ✅} `WEDATA_LLM_ENDPOINT`：Agent LLM 推理网关地址
>    - {❌ or ✅} `WEDATA_SDK_ENDPOINT`：WeData SDK API 端点
>
> ⚠️ **还有 {N} 个必填项未配置！** 请先完成上述 ❌ 标记的配置项再启动。

If ALL required fields are filled, replace the warning line with:
> ✅ **所有必填项已配置完成！**

The required fields and their sources:

```bash
# Tencent Cloud credentials
LOCAL_SECRET_ID=<your SecretId>
LOCAL_SECRET_KEY=<your SecretKey>

# WeData platform
# 可从 WeData 控制台 URL 中获取，例如：
# https://lakehouse-test.cloud.tencent.com/agent/detail/xxx?o=17678671667189298&r=1
# 其中 o 参数（17678671667189298）即为 workspace ID
WEDATA_WORKSPACE_ID=<your workspace id>
WEDATA_APP_KEY=<your app key from WeData console>

# LLM endpoints (required for Agent inference)
WEDATA_LLM_ENDPOINT=http://wedata.tencentcloudapi.com
WEDATA_SDK_ENDPOINT=wedata.tencentcloudapi.com
```

⚠️ `WEDATA_LLM_ENDPOINT` and `WEDATA_SDK_ENDPOINT` are **required** for Agent LLM inference. Without them the Agent cannot call the LLM. The default values in `.env.local.example` are usually correct and can be kept as-is.

Optional fields:

```bash
LOCAL_TOKEN=<temporary token, only if using temporary credentials>
WEDATA_REGION=ap-guangzhou
WEDATA_APP_PORT=8080
```

### Step 6: Explain each key briefly

| Key | Required | Meaning |
|-----|----------|---------|
| `LOCAL_SECRET_ID` | Yes | Tencent Cloud SecretId |
| `LOCAL_SECRET_KEY` | Yes | Tencent Cloud SecretKey |
| `LOCAL_TOKEN` | No | Temporary credential token (only for temporary keys) |
| `WEDATA_WORKSPACE_ID` | Yes | WeData workspace ID |
| `WEDATA_LLM_ENDPOINT` | Yes | LLM gateway URL for AsyncWedataOpenAI (default is usually correct) |
| `WEDATA_SDK_ENDPOINT` | Yes | WeData SDK API endpoint for TC3-HMAC-SHA256 signing (default is usually correct) |
| `WEDATA_REGION` | No | Region, default is `ap-guangzhou` |
| `WEDATA_APP_NAME` | No | App name, must match `app.yaml` |
| `WEDATA_APP_PORT` | No | Local service port, default 8080 |
| `WEDATA_APP_KEY` | Yes | App Key assigned by WeData platform after App creation (get it from WeData Console → App Management → App Details) |


### Step 7: Optional MLflow Trace setup

MLflow is **optional** and not required for the Agent to run. It provides Trace visualization (full LLM call chain, tool calls, latency).

If the user wants local MLflow Tracing, tell them to uncomment this line in `.env.local`:

```bash
MLFLOW_TRACKING_URI=http://localhost:5000
```

The `start.sh` script will **automatically** detect this and start a local MLflow Server — no need to run a separate script.

Behavior summary:
- `MLFLOW_TRACKING_URI` points to localhost → `start.sh` auto-starts local MLflow
- `MLFLOW_TRACKING_URI` points to a remote URL → uses the remote server directly
- `MLFLOW_TRACKING_URI` not set → MLflow is fully skipped, Agent runs normally

Advanced MLflow options (rarely needed):
- `MLFLOW_PORT` — custom port (default 5000)
- `MLFLOW_HOST` — bind address (default 0.0.0.0)
- `MLFLOW_EXPERIMENT_ID` — experiment ID (default 0)

### Step 8: Install dependencies early

After `.env.local` is configured, install Python dependencies immediately to catch errors early:

```bash
pip install -r requirements.txt
```

If any installation errors occur, help the user resolve them before proceeding.

### Step 9: Ask the user to choose a startup mode

Before proceeding, present the user with **two options** and wait for their choice:

> 请选择启动方式：
>
> **选项 1**：🚀 直接启动 Agent
> — 跳过工具示例，直接提供启动命令，由你自己在终端执行
>
> **选项 2**：🛠️ 根据需求生成本地 function_tool 并添加到 Agent 中后提供启动命令
> — 会根据你的实际需求，按需生成对应的本地 `function_tool`（如查表详情、执行 SQL 查询等），注册到 Agent 后提供启动命令。适合想快速体验工具调用的用户

Wait for the user's choice before continuing — jumping ahead would skip the tool generation flow if they wanted Option 2, and that can't be undone easily.

---

**If the user chooses Option 1:**

Continue to Step 10 below — directly provide the startup command.

---

**If the user chooses Option 2:**

Ask the user what they want to do (e.g., "查表详情"、"执行 SQL"、"都要"), then read and execute the **wedata-local-mcp-example** skill. That skill will automatically detect the user's intent and generate only the relevant tool(s).

When delegating, make sure the user's answer (their stated intent) is included as context so that `wedata-local-mcp-example` can pick it up for intent detection — otherwise the skill will have no message to detect from and may fall back to generating both tools unnecessarily.

Do NOT continue to Step 10 — the **wedata-local-mcp-example** skill will handle tool generation, agent registration, and providing the startup command.

### Step 10: Provide the startup command to the user

Tell the user to open a terminal, `cd` to the project root, and run:

```bash
./scripts/start.sh
```

Explain to the user:
- The script runs in the **foreground** — press `Ctrl+C` to stop the service
- After startup, access the app at `http://localhost:8080` (or the configured `WEDATA_APP_PORT`)
- Logs are stored at `data/logs/backend.log`

## Example response structure

When helping the user, prefer a concise checklist like this:

1. ✅ Checked `python3` and `pip`
2. ✅ Created `.env.local` from `.env.local.example` if missing
3. ✅ Asked user to get Tencent Cloud `SecretId` and `SecretKey`
4. 🔧 Checked `.env.local` required fields:
    - ❌ `LOCAL_SECRET_ID`：未配置
    - ❌ `LOCAL_SECRET_KEY`：未配置
    - ❌ `WEDATA_WORKSPACE_ID`：未配置
    - ❌ `WEDATA_APP_KEY`：未配置
    - ✅ `WEDATA_LLM_ENDPOINT`：已配置
    - ✅ `WEDATA_SDK_ENDPOINT`：已配置
    - ⚠️ **还有 4 个必填项未配置！**
5. ✅ Optionally enabled MLflow Trace
6. ✅ Installed dependencies with `pip install -r requirements.txt`
7. ❓ Asked user to choose startup mode:
    - Option 1: Provide the startup command → `./scripts/start.sh`
    - Option 2: Ask user intent, then generate relevant function tool(s) → execute **wedata-local-mcp-example** skill
