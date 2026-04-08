---
name: wedata-deploy
description: "Upload code and deploy WeData Agent App to remote platform. Use when: (1) User wants to deploy the app, (2) User says 'deploy', 'upload', 'publish', 'release', '部署', '上传', '发布', '上线', '推送代码', '上传并部署', '远程部署', (3) User wants to push local code to WeData platform, (4) User wants to trigger a remote deployment."
---

# WeData Deploy

This skill is for the **WeData** template only.

## What this skill does

Use this skill to help the user **upload local code and deploy** the WeData Agent App to the remote platform. The workflow is:

1. Verify that `.env.local` exists and has required configuration
2. Verify required CLI tools are installed
3. Optionally do a dry-run preview first
4. Execute the upload + deploy pipeline via `deploy.sh`

## Prerequisites

The user should have:

- Completed the **wedata-quickstart** skill (`.env.local` is configured)
- **openssl**, **curl**, **jq**, **base64** installed
- Network access to Tencent Cloud API

## Available scripts overview

| Script | Purpose |
|--------|---------|
| `scripts/pack.sh` | Pack project code into `.tar.gz` (respects `.gitignore`) |
| `scripts/upload.sh` | Pack + Base64 encode + call `UploadAppCodePackage` API |
| `scripts/deploy.sh` | Call `DeployApp` API; with `-u` flag, uploads first then deploys |
| `scripts/deploy.sh -u` | **Upload + Deploy** in one command (recommended) |

## AI execution instructions

When this skill is used, follow these steps in order.

### Step 1: Check `.env.local` exists and has required fields

Read `.env.local` in the project root. Verify these fields are set (not placeholder values):

- `LOCAL_SECRET_ID` — must not be `your-secret-id`
- `LOCAL_SECRET_KEY` — must not be `your-secret-key`
- `WEDATA_WORKSPACE_ID` — must not be `your-workspace-id`
- `WEDATA_APP_KEY` — must not be `your-app-key`
- `WEDATA_SDK_ENDPOINT` — should have a valid endpoint

If `.env.local` does not exist or required fields are missing/placeholder:
- Tell the user to run the **wedata-quickstart** skill first, or manually configure `.env.local`
- Do NOT proceed until configuration is confirmed

### Step 2: Check required CLI tools

Run:

```bash
command -v openssl && command -v curl && command -v jq && command -v base64
```

If any tool is missing, tell the user how to install it:
- macOS: `brew install openssl curl jq coreutils`
- Linux: `apt-get install openssl curl jq coreutils` or equivalent

### Step 3: Ask the user to choose a deployment mode

Present the user with these options:

> Please choose a deployment mode:
>
> **Option 1**: 📦 Upload code only (no deployment)
> — Package and upload local code to the remote platform without triggering a redeployment
>
> **Option 2**: 🚀 Upload code and deploy (recommended)
> — Package and upload the latest code, then automatically trigger a remote deployment
>
> **Option 3**: ⚡ Deploy only (using existing remote code)
> — Skip uploading new code and trigger a deployment using the code package already on the remote platform
>
> **Option 4**: 🔍 Preview mode (dry-run)
> — Only preview the operations and parameters that would be executed, without actually running anything

**Important:** You MUST wait for the user to respond before proceeding. Do NOT assume a default choice.

---

**If the user chooses Option 1 (upload only):**

Run:

```bash
./scripts/upload.sh
```

This will:
1. Call `pack.sh` to package the project code (respecting `.gitignore`)
2. Base64 encode the package
3. Call `UploadAppCodePackage` API to upload

---

**If the user chooses Option 2 (upload + deploy, recommended):**

Run:

```bash
./scripts/deploy.sh -u -y
```

This will:
1. Call `upload.sh` internally to pack and upload code
2. Then call `DeployApp` API to trigger deployment
3. `-y` skips the interactive confirmation prompt

---

**If the user chooses Option 3 (deploy only):**

Run:

```bash
./scripts/deploy.sh -y
```

This will:
1. Call `DeployApp` API using the code already on the remote platform
2. `-y` skips the interactive confirmation prompt

---

**If the user chooses Option 4 (dry-run preview):**

Run:

```bash
./scripts/deploy.sh -u -d
```

This will:
1. Show upload parameters and deployment parameters
2. Does NOT actually upload or deploy

After dry-run, ask the user if they want to proceed with the actual deployment.

### Step 4: Handle the result

After execution:

**On success:**
- Show the user the output summary (RequestId, WorkspaceId, AppKey, etc.)
- Tell the user to check deployment progress in the WeData Console
- Remind them they can view logs with `./scripts/logs.sh`

**On failure:**
- Show the error message clearly
- Common issues and solutions:

| Error | Possible Cause | Solution |
|-------|---------------|----------|
| Missing SecretId/SecretKey | `.env.local` not configured | Run wedata-quickstart skill |
| Missing WorkspaceId/AppKey | `.env.local` incomplete | Fill in WEDATA_WORKSPACE_ID and WEDATA_APP_KEY |
| Package too large (>15MB) | Too many files included | Use `-e` to exclude unnecessary directories |
| API authentication error | Wrong AK/SK | Verify credentials at https://console.cloud.tencent.com/cam/capi |
| Network error | No internet / firewall | Check network connectivity to the API endpoint |

### Step 5: Advanced options (only if user asks)

If the user needs to customize the deployment, explain these options:

**Exclude extra files during upload:**

```bash
./scripts/deploy.sh -u -y -e "docs/" -e "tests/"
```

**Use verbose mode for debugging:**

```bash
./scripts/deploy.sh -u -y -v
```

**Specify workspace and app key via CLI (override .env.local):**

```bash
./scripts/deploy.sh -u -y -w <workspace-id> -a <app-key>
```

**Use a custom API endpoint:**

```bash
./scripts/deploy.sh -u -y -H wedata.tencentcloudapi.com
```

**Upload a pre-built package:**

```bash
./scripts/upload.sh -i /path/to/my-app.tar.gz
```

## Example response structure

When helping the user, prefer a concise checklist:

1. ✅ Verified `.env.local` configuration
2. ✅ Verified CLI tools (openssl, curl, jq, base64)
3. ❓ Asked user to choose deployment mode
4. 🚀 Executed deployment command
5. ✅ Deployment triggered successfully (RequestId: xxx)
6. 📋 Reminder: Check progress in WeData Console
