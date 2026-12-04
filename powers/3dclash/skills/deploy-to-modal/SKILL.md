---
name: deploy-to-modal
description: Deploy the 3DClash server and web app to Modal using OpenRouter's free Nemotron model
---

# Deploy 3DClash to Modal

Run these from a checkout of the 3DClash repository. Never print or commit secrets.

## Step 1: Prerequisites

- A [Modal](https://modal.com) account and the CLI: `uv tool install modal` (or `pip install modal`), then `modal setup`.
- Node.js 22.12 or newer and uv (see the repository README).
- An OpenRouter API key from https://openrouter.ai/keys. The person must create it and put it in their own shell.

## Step 2: Build the web app

```text
npm ci --prefix web
npm run build --prefix web
```

On Windows PowerShell use `npm.cmd` instead of `npm`.

## Step 3: Create the Modal secret

Ask the person to run this themselves so the key never passes through chat. `CLASH3D_OWNER_TOKEN` must be 24 or more
characters. Make one with `python -c "import secrets; print(secrets.token_urlsafe(32))"`.

```text
modal secret create 3dclash-ai META_API_KEY=<openrouter key> CLASH3D_OWNER_TOKEN=<token> --force
```

## Step 4: Deploy

```text
modal deploy deploy/modal_app.py
```

The model defaults are in `deploy/modal_app.py`: `nvidia/nemotron-3.5-super-vl:free` for proposals and chat and
`google/gemma-4-31b-it:free` for second tries. Both accept images and tool calls. To change a model, edit
`META_MODEL` or `META_ESCALATION_MODEL` there and deploy again. Voice input and Show it built need Meta-only endpoints
and stay off.

## Step 5: Check it

Open the printed `*.modal.run` address. Open `/api/samples` on it and expect JSON with `files` and `demos`. Open a demo
and run a check. Then set `CLASH3D_MCP_URL` to `<address>/mcp` for this power.

## Free-tier cautions

Free OpenRouter models are rate-limited and can change or disappear. If proposals start failing with 429 or 404
errors, check the model list at https://openrouter.ai/models?max_price=0 and update `META_MODEL`.
