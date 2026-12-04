"""The public demo on Modal: one container serves the built web app and the API from one origin.

    cd web && npm ci && npm run build && cd ..
    modal secret create 3dclash-ai META_API_KEY=<openrouter key> CLASH3D_OWNER_TOKEN=<24+ chars>   # once
    modal deploy deploy/modal_app.py

The demo models are the *.ifc files in samples/ at deploy time, and the sample clash reports are in samples/reports/
(not in git; see samples/README.md).

One container, always: open scenes (and their edits) live in that process's memory, and so do the proposal
limits. A second container would answer "Model not loaded" to half the requests. It is kept warm, so a visitor
after a quiet spell never waits for a fresh one.
"""
import os
from pathlib import Path

import modal

ROOT = Path(__file__).resolve().parents[1]
APP_DIR = "/app"

image = (
    modal.Image.debian_slim(python_version="3.13")
    .apt_install("libpango-1.0-0", "libpangoft2-1.0-0", "libharfbuzz0b", "libharfbuzz-subset0", "fonts-dejavu-core",  # WeasyPrint (PDF reports)
                 "libgl1")  # OpenCASCADE's Python bindings (STEP models) link libGL and X11
    .uv_sync(str(ROOT / "server"))
    .env({
        "META_API_BASE_URL": "https://openrouter.ai/api/v1",
        "META_MODEL": "nvidia/nemotron-3.5-super-vl:free",   # must accept images and tool calls
        "META_ESCALATION_MODEL": "google/gemma-4-31b-it:free",
        "META_REASONING_EFFORT": "",         # left out of requests: some hosts reject effort values
        "META_ESCALATION_EFFORT": "",
        "CLASH3D_PROPOSE_PER_HOUR": "20",    # per visitor; every proposal is a model call, a plan costs
        "CLASH3D_PROPOSE_PER_DAY": "300",    # one per clash pair; for everyone
        "CLASH3D_TRUST_FORWARDED": "0",      # Modal's edge strips a client's X-Forwarded-For and sets none; the peer is
                                               # the visitor (measured Oct 30; limits.client_id): trust no header
        "CLASH3D_MAX_SCENES": "8",           # open model sets kept in memory
        "CLASH3D_MAX_REPORTS": "8",          # open clash reports (uploads are deleted when dropped)
        "CLASH3D_UPLOAD_MAX_MB": "150",
        "CLASH3D_ESCALATE_PER_HOUR": "3",    # second tries per visitor (each also a proposal)
        "CLASH3D_ESCALATE_PER_DAY": "30",    # for everyone (docs/escalation.md)
        "CLASH3D_BUILT_VIEWS": "0",          # Show it built needs Meta-only image endpoints: keep it off
        "CLASH3D_BUILT_PER_HOUR": "6",       # built views per visitor (unused while Show it built is off)
        "CLASH3D_BUILT_PER_DAY": "60",       # for everyone
        "CLASH3D_CHAT_PER_HOUR": "40",       # chat messages per visitor; each is one or more model calls
        "CLASH3D_CHAT_PER_DAY": "1500",
        "CLASH3D_VOICE_PER_HOUR": "60",      # spoken messages per visitor (voice needs a Meta-only endpoint; unavailable on OpenRouter)
        "CLASH3D_VOICE_PER_DAY": "2000",
        "CLASH3D_MODEL_UPLOAD_MAX_MB": "150",   # opens through the page in about two minutes (docs/uploads.md)
        "CLASH3D_SCENE_BUDGET_MB": "300",       # open models' IFC bytes held: two of the biggest, about 2.5 GB
        "CLASH3D_MODEL_UPLOADS_PER_HOUR": "10",  # visitors' own models (IFC or STEP), per visitor; for everyone
        "CLASH3D_MODEL_UPLOADS_PER_DAY": "200",
        "CLASH3D_PUBLIC_URL": os.environ.get("CLASH3D_PUBLIC_URL", ""),   # set at deploy time to the site's address; MCP clients show it
        "CLASH3D_LINKS_PER_HOUR": "10",      # agent links (MCP) a visitor can make; for everyone a day
        "CLASH3D_LINKS_PER_DAY": "500",
        "CLASH3D_AGENT_CALLS_PER_HOUR": "600",  # MCP tool calls per link (fixes are also charged as proposals)
        "CLASH3D_OPEN_WEIGHTS": "0",         # titles and triage on the main model unless the owner switches the open-weights
                                               # model on (owner settings; kept in the "3dclash-settings" Modal Dict)
    })
    .add_local_dir(ROOT / "server" / "clash3d", f"{APP_DIR}/server/clash3d", ignore=["__pycache__"])
    .add_local_dir(ROOT / "web" / "dist", f"{APP_DIR}/web/dist")
    # Models (IFC and STEP), sample clash reports with their images, and the STEP demo's ready conversion
    # (samples/step-cache: the converted IFC and its manifest, so the first visitor after a restart does not wait).
    .add_local_dir(ROOT / "samples", f"{APP_DIR}/samples",
                   ignore=lambda p: p.suffix.lower() not in {".ifc", ".step", ".stp", ".json", ".xml", ".png", ".jpg", ".jpeg"})
)

app = modal.App("3dclash")


@app.function(
    image=image,
    secrets=[modal.Secret.from_name("3dclash-ai")],
    cpu=2,
    memory=4096,
    max_containers=1,
    min_containers=1,  # kept warm: no cold start, and open models outlive a quiet spell (about $3 a
                       # day, docs/architecture/17); 0 lets it stop after the idle window below
    scaledown_window=20 * 60,
    timeout=10 * 60,  # a proposal with retries can take a few minutes
)
@modal.concurrent(max_inputs=64)  # linked pages hold an events stream each
@modal.asgi_app()
def web():
    import sys

    sys.path.insert(0, f"{APP_DIR}/server")
    from clash3d.app import app as fastapi_app

    return fastapi_app
