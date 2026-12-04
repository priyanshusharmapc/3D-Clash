# Template

The reusable core. Today it lives in `server/clash3d/` and `web/`, and moving it here is a later step. Nothing in the core is specific to buildings or machines. Each app supplies its own models and rules in `apps/`.

| Template part | Where it is now |
|---|---|
| Model loader (IFC, STEP) | `server/clash3d/scene.py`, `server/clash3d/step.py` |
| Geometry check | `server/clash3d/verify.py`, `server/clash3d/checks.py` |
| Fix loop | `server/clash3d/agent.py` |
| Edits | `server/clash3d/edits.py` |
| MCP server | `server/clash3d/mcp_server.py` |
| Viewer | `web/` |
| App rules format | `apps/<name>/app.json` |
