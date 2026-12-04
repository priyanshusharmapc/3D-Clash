# 3DClash

**An AI design coordinator for buildings and machines.**

On a building or a machine, separate teams design separate parts. When the designs come together, parts collide: a duct through a beam, a cable tray through a pipe. 3DClash finds each collision, asks an AI to suggest real edits that fix it, and proves every edit with geometry before a person sees it.

- **Fixes, not just findings.** Each suggestion is a real edit to the 3D model: move, offset, trim, resize, reroute or add an opening.
- **Every fix proven before you see it.** A geometry check confirms that the clash is gone, the required gap is kept, and nothing new is hit. A fix that fails goes back to the AI with the reason.
- **One core, two domains.** The same loop works on buildings (IFC) and machines (STEP). Only the rules change.

## How it works

1. **Check.** Every pair of open models, and each model against itself, is tested for hard clashes and duplicates.
2. **Sort.** Triage labels each clash as real, by design, not physical, or a model error. Insights groups patterns and root causes.
3. **Propose.** The AI reads pictures of the clash and the model's own data, then suggests one to three edits.
4. **Verify.** Each edit is applied to a copy and checked by geometry. Failures are retried with what they hit.
5. **Review and apply.** You compare Before and After in 3D, accept a fix, and export the result.
6. **Hand off.** Export the edited IFC and STEP files, a PDF report per team, and BCF 2.1 issues.

## Project status

| Area | State |
|---|---|
| Web app, server, geometry checks, fixes, reports, MCP | Working. See [Run locally](#run-locally) |
| `template/` reusable core | Planned. Folder is empty |
| `apps/building/` and `apps/machine/` | Planned. Folders are empty |
| `powers/3dclash/` Kiro Power | Written, not yet tested in Kiro. See [Kiro Power](#kiro-power) |

The full plan is in [docs/PLAN.md](docs/PLAN.md).

## Repository layout

| Folder | Contents |
|---|---|
| `web/` | React and Vite web app: 3D viewer, clash list, fixes and chat |
| `server/` | Python FastAPI server (package `clash3d`): model loading, geometry checks, AI proposals, HTTP API and MCP |
| `deploy/` | Modal deployment for the public demo |
| `samples/` | Bundled synthetic IFC and STEP demo models ([provenance](samples/README.md)) |
| `docs/` | Plan, architecture guide and feature notes |
| `evals/` | Real-model evaluation harness, separate from the unit tests |
| `spikes/` | Early feasibility experiments ([notes](spikes/README.md)) |
| `assets/brand/3dclash/` | Identity and motion kit ([notes](assets/brand/3dclash/README.md)) |
| `powers/3dclash/` | Kiro Power: skills and MCP config for fixing clashes from Kiro chat |
| `template/`, `apps/` | Planned folders, see [Project status](#project-status) |
| `.kiro/` | Kiro specs, steering, hooks, agents and settings |

## Run locally

### 1. Prerequisites

- [Git](https://git-scm.com/downloads)
- [Node.js](https://nodejs.org/en/download) LTS, version 22.12 or newer, with npm
- [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs Python 3.13 for this project, so you do not need to install Python separately.
- A current desktop browser with WebGL. Internet access is needed to install dependencies and use AI features.

On Windows, install uv and Node.js with winget, then close and reopen PowerShell so it sees the new PATH:

```powershell
winget install --id=astral-sh.uv -e
winget install --id=OpenJS.NodeJS.LTS -e
```

Check the install:

```powershell
git --version
uv --version
node --version
npm.cmd --version
```

In PowerShell, use `npm.cmd` instead of `npm`. Windows can block the `npm.ps1` wrapper when script execution is disabled. On macOS and Linux, use `npm`.

On Ubuntu or Debian, also install the OpenCASCADE runtime library: `sudo apt install libgl1`. PDF reports need [extra system libraries](#pdf-system-libraries). You can skip them until you want reports.

### 2. Clone and install

```text
git clone https://github.com/priyanshusharmapc/3D-Clash.git
cd 3D-Clash
uv python install 3.13
uv sync --project server --locked --python 3.13
npm.cmd ci --prefix web
```

`npm ci` also copies the viewer's WebAssembly files into `web/public/wasm/`. The Python environment is created in `server/.venv/` and needs no manual activation. The Python package is named `clash3d`, and its settings use the `CLASH3D_` prefix.

Create the local configuration at the repo root. The command keeps an existing `.env`.

```powershell
# Windows PowerShell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

```bash
# macOS / Linux
test -f .env || cp .env.example .env
```

API keys can stay empty for geometry checks. See [Enable AI features](#enable-ai-features) to get fix proposals.

### 3. Start the servers

Terminal 1, from the repo root:

```text
cd server
uv run --locked uvicorn clash3d.app:app --reload --reload-dir clash3d --host 127.0.0.1 --port 8000
```

Terminal 2, from the repo root:

```text
cd web
npm.cmd run dev -- --host 127.0.0.1 --port 5173 --strictPort
```

Open <http://127.0.0.1:5173>. Vite forwards `/api` requests to the Python server on port 8000. To check the API on its own, open <http://127.0.0.1:8000/api/samples>. It should return JSON with `files` and `demos`.

Stop a server with Ctrl+C. A server restart discards open scenes and unexported edits, so export anything you want to keep first.

### 4. Try it without an API key

Generate a small synthetic model from the repo root:

```text
uv run --directory server --locked python -m clash3d.fixtures ../samples/fixture-clash.ifc
```

1. Refresh the page and open **Menu**. Under **Models**, untick the four Northbank files, tick `fixture-clash.ifc`, and choose **Open 1 model**.
2. Choose **Check 3 elements**, then pick clash **#1** (the beam and the duct).
3. Expand **Try a move yourself**, enter **-0.80** in **Move A vertically (m)**, and choose **Check this move**.
4. Expect **Clear A, nearest +50 mm**. A move of **-0.40** clears the beam but hits the pipe. Move checks are previews and do not change the source file.

### Demo models

[samples/](samples/README.md) holds eight synthetic IFC and STEP files, about 15 MB in total. A normal clone includes them, and no separate download or Git LFS is needed. They contain no customer data.

| Demo | Files | Notes |
|---|---|---|
| **Northbank** (building) | Architecture, MEP, Site and Structure IFC files, plus Grids and a fixed MEP revision | The demo card opens the four main files. The fixed revision is for comparing against 3DClash's fixes |
| **PC-03 palletising cell** (machine) | STEP Rev A with planted problems, and a fixed Rev B | The first STEP conversion takes longer. AI part classification needs a model key |

### Enable AI features

3DClash talks to any host with an OpenAI-style `/chat/completions` endpoint. The default is [OpenRouter](https://openrouter.ai) with the free `nvidia/nemotron-3.5-super-vl:free` model, which accepts images and tool calls. Create a key at <https://openrouter.ai/keys>, then edit the root `.env`:

```text
META_API_BASE_URL=https://openrouter.ai/api/v1
META_API_KEY=<your key>
META_MODEL=nvidia/nemotron-3.5-super-vl:free
META_ESCALATION_MODEL=google/gemma-4-31b-it:free
```

The `META_` prefix is historical. These are generic settings, and any other OpenAI-compatible host works the same way. The model must accept images and tool calls, because proposals send pictures of each clash. Write values without quotes or inline comments, keep `.env` out of git, and restart the Python server after changes. Existing process environment variables override `.env`.

| Feature | Credentials |
|---|---|
| IFC viewing, clash detection, measuring, manual move checks | None |
| Proposals, chat, AI triage and titles, coordinated plans, report text | `META_API_KEY` |
| STEP conversion | None for geometry. AI part classification needs a model key. Without it, parts use generic IFC classes |
| Optional separate triage model | `TRIAGE_API_KEY` plus `CLASH3D_OPEN_WEIGHTS=1` |
| Voice input and Show it built | Not available. They use Meta-only endpoints |

Free models have rate limits and can change or disappear without notice. If requests start failing, pick another model from <https://openrouter.ai/models?max_price=0> that supports images and tool calls. All settings are listed in the [configuration reference](docs/architecture/15-requirements-settings-and-config.md).
### PDF system libraries

Install these before generating PDF reports or running the full server tests. Python packages alone do not install Pango. See [WeasyPrint's installation guide](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#installation).

- **Ubuntu/Debian:** `sudo apt install libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz0b libharfbuzz-subset0 fonts-dejavu-core libgl1`
- **macOS (Homebrew):** `brew install pango libffi`
- **Windows:** install [MSYS2](https://www.msys2.org/), then run `pacman -S mingw-w64-ucrt-x86_64-pango` in its UCRT64 shell. If Python cannot find the DLLs, set `$env:WEASYPRINT_DLL_DIRECTORIES = 'C:\msys64\ucrt64\bin'` in the terminal that starts the server (adjust for your MSYS2 path).

Check discovery from the repo root: `uv run --directory server --locked python -m weasyprint --info`

### Updating

Accepted edits live in server memory until you export them, so export first.

1. Export any edits you want to keep and let running checks finish.
2. Stop both servers with Ctrl+C.
3. Run `git status --short`. Commit or stash local changes before pulling.
4. Update and reinstall:

   ```powershell
   git switch main
   git pull --ff-only origin main
   uv sync --project server --locked --python 3.13
   npm.cmd ci --prefix web
   ```

   `--ff-only` stops if your local `main` has diverged. Resolve that before continuing.
5. Restart both servers and refresh the browser.

While developing, Vite hot-reloads web changes and uvicorn's `--reload-dir clash3d` restarts the server on edits under `server/clash3d/` only. Any restart drops open models, fixes and checks, and the page offers to reopen them.

### Troubleshooting

| Symptom | Check |
|---|---|
| `uv`, `node` or `npm` is missing | Install the prerequisites and reopen the terminal. If `python` opens the Windows Store, use the `uv` commands above instead |
| `npm.ps1 cannot be loaded because running scripts is disabled` | Use `npm.cmd` in PowerShell |
| Port 8000 or 5173 is busy | Stop the process using it. Keep port 8000 unless you also change the proxy in `web/vite.config.ts` |
| Page loads but API requests fail | Confirm both terminals are running, open `/api/samples` on port 8000, and read the Python terminal's error |
| Demo cards or files are missing | Confirm the eight files exist in `samples/` and appear in `/api/samples`. Restart the server after restoring files |
| Viewer reports missing `.wasm` files | Run `npm.cmd run copy-wasm --prefix web` from the repo root, refresh, and check that WebGL is enabled |
| AI request fails | Check the root `.env`, model access and quota, then restart the server |
| PDF reports fail with a missing-library error | Install the [PDF system libraries](#pdf-system-libraries) |
| Open models vanish and the terminal shows `WatchFiles detected changes in '.venv\...'` | The server was started without `--reload-dir clash3d`. Restart it with the command in step 3 |
| MCP client cannot connect through port 5173 | Use `http://127.0.0.1:8000/mcp` with the app's pairing token. Vite proxies `/api`, not `/mcp` |

## Tests

From the repo root, after installing dependencies (and the PDF libraries for the server suite):

```text
uv run --directory server --locked pytest -q
npm.cmd run build --prefix web
npm.cmd test --prefix web
```

The unit tests use synthetic models and scripted AI responses, so they need no API keys. The real-model [evals](evals/README.md) are separate and may need extra data and paid model calls.

## Deploy the public demo (Modal)

Optional. Local development needs no Modal account. One container serves the built web app and the API from the same origin ([`deploy/modal_app.py`](deploy/modal_app.py)). The model settings (OpenRouter, Nemotron 3.5 Super VL, Gemma 4 for second tries) are set in that file.

1. Create a [Modal](https://modal.com) account, install the CLI (`uv tool install modal`) and run `modal setup`.
2. Build the web app and create the secret. Generate the owner token with `python -c "import secrets; print(secrets.token_urlsafe(32))"`.

   ```bash
   cd web && npm ci && npm run build && cd ..
   modal secret create 3dclash-ai META_API_KEY="<openrouter key>" CLASH3D_OWNER_TOKEN="<owner token>" --force
   ```

3. Deploy:

   ```bash
   modal deploy deploy/modal_app.py
   ```

4. Open the `*.modal.run` address Modal prints. Check `/api/samples` on it, then open a demo and run a check.

Also set `CLASH3D_PUBLIC_URL` to that address in your shell before the next deploy, so MCP clients show it. For the STEP conversion cache and Modal CLI details, see the [deployment guide](docs/architecture/17-deployment-and-operations.md).

The deployment runs a single container on purpose, because open models and edits live in server memory. The container stays warm (`min_containers=1`, about $3 a day at Modal's list prices). Set it to 0 to stop after 20 idle minutes, at the cost of a cold start for the next visitor. Proposals are capped per visitor and per day (`CLASH3D_PROPOSE_PER_HOUR`, `CLASH3D_PROPOSE_PER_DAY` in `deploy/modal_app.py`) to stay within the free model's rate limit. **Check this move** is not limited.

### Owner settings

Set `CLASH3D_OWNER_TOKEN` (24 or more characters, stored in the `3dclash-ai` Modal secret, never in git) and open the site with `#owner` to unlock the gear in the header. It has two scopes:

- **For me:** reasoning effort, the separate triage model on or off, second tries, and skipping the demo caps. Applies to your own requests and is kept in that browser.
- **For everyone:** the same model settings for every visitor, stored in the `3dclash-settings` Modal Dict (or a local JSON file) so they survive restarts.

Your own settings win over the shared ones, and the shared ones win over the environment.

## Kiro Power

[`powers/3dclash/`](powers/3dclash/) packages 3DClash as a [Kiro Power](https://kiro.dev/docs/powers/create/). It adds an MCP connection to a running 3DClash server and two skills: `fix-clashes` (detect, check edits, apply, report, export) and `deploy-to-modal`. With the power, Kiro's own model proposes the edits and 3DClash's geometry check proves them, so the proposing runs on your Kiro plan and the check tools need no model key on the server. The server's own AI (the propose_fixes tool, triage, titles) still uses the OpenRouter key if one is set.

Install: in Kiro, open the Powers panel, choose **Add Custom Power**, then **Import power from GitHub**, and enter `https://github.com/priyanshusharmapc/3D-Clash`. If Kiro does not find the power at the repository root, clone the repository and use **Import power from a folder** on `powers/3dclash`.

Connect: set these before starting Kiro.

```text
CLASH3D_MCP_URL=https://<your-app>.modal.run/mcp     # or http://127.0.0.1:8000/mcp locally
CLASH3D_MCP_TOKEN=<token from "Connect an agent" in the web app>
```

The token is tied to the models you have open in the web app and expires 12 hours after its last use.
## Documentation

- [docs/architecture/](docs/architecture/README.md) covers the product, architecture, flows, server and web code, geometry, fixes, AI prompts, API and MCP, files in and out, configuration, security, deployment, tests, demo data and decisions.
- Feature designs are in [docs/](docs/): detection, edits, requirements, MCP, STEP import, uploads and more.
- [docs/PLAN.md](docs/PLAN.md) describes the plan for the reusable template, the two apps and the Kiro integrations. Its AWS Bedrock sections are superseded by the OpenRouter setup above.
- [docs/brand-assets.md](docs/brand-assets.md) describes the brand kit.

## Licence

This repository does not include a licence file. Dependencies keep their own licences: IfcOpenShell (LGPL-3.0), web-ifc (MPL-2.0), three.js (MIT), React (MIT).
