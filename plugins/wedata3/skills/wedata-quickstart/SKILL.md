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

> 🔧 **Key Configuration**
>
> Before starting, you need to manually configure the following in your `.env.local` file:
>
> **Required fields:**
>
> 1. **Tencent Cloud AK/SK:**
>    - {❌ or ✅} `LOCAL_SECRET_ID`: Tencent Cloud SecretId
>    - {❌ or ✅} `LOCAL_SECRET_KEY`: Tencent Cloud SecretKey
>
> 2. **WeData platform info:**
>    - {❌ or ✅} `WEDATA_WORKSPACE_ID`: Workspace ID (from the WeData Console)
>    - {❌ or ✅} `WEDATA_APP_KEY`: App Key (from WeData App Management)
>
> 3. **LLM inference endpoints:**
>    - {❌ or ✅} `WEDATA_LLM_ENDPOINT`: Agent LLM inference gateway URL
>    - {❌ or ✅} `WEDATA_SDK_ENDPOINT`: WeData SDK API endpoint
>
> ⚠️ **{N} required field(s) are not yet configured!** Please complete the items marked ❌ above before starting.

If ALL required fields are filled, replace the warning line with:
> ✅ **All required fields are configured!**

The required fields and their sources:

```bash
# Tencent Cloud credentials
LOCAL_SECRET_ID=<your SecretId>
LOCAL_SECRET_KEY=<your SecretKey>

# WeData platform
# You can find this in the WeData Console URL, e.g.:
# https://lakehouse-test.cloud.tencent.com/agent/detail/xxx?o=17678671667189298&r=1
# The 'o' parameter (17678671667189298) is the workspace ID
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

### Step 9: Provide the startup command and next steps

Tell the user to open a terminal, `cd` to the project root, and run:

```bash
./scripts/start.sh
```

Explain to the user:
- The script runs in the **foreground** — press `Ctrl+C` to stop the service
- After startup, access the app at `http://localhost:8080` (or the configured `WEDATA_APP_PORT`)
- Logs are stored at `data/logs/backend.log`

## Next Steps

After quickstart completes:

1. **Discover available tools** — Run `python .codebuddy/skills/discover-tools/scripts/discover_mcp_servers.py` to find available MCP servers in your workspace (see **discover-tools** skill)
2. **Test locally** — Start the app with `./scripts/start.sh` and try chatting with the agent

## Example response structure

When helping the user, prefer a concise checklist like this:

1. ✅ Checked `python3` and `pip`
2. ✅ Created `.env.local` from `.env.local.example` if missing
3. ✅ Asked user to get Tencent Cloud `SecretId` and `SecretKey`
4. 🔧 Checked `.env.local` required fields:
    - ❌ `LOCAL_SECRET_ID`: not configured
    - ❌ `LOCAL_SECRET_KEY`: not configured
    - ❌ `WEDATA_WORKSPACE_ID`: not configured
    - ❌ `WEDATA_APP_KEY`: not configured
    - ✅ `WEDATA_LLM_ENDPOINT`: configured
    - ✅ `WEDATA_SDK_ENDPOINT`: configured
    - ⚠️ **4 required fields are not yet configured!**
5. ✅ Optionally enabled MLflow Trace
6. ✅ Installed dependencies with `pip install -r requirements.txt`
7. 🚀 Provided startup command → `./scripts/start.sh`
