---
inclusion: always
---
# Tech

- Server: Python 3.13, FastAPI, IfcOpenShell, OpenCASCADE (cadquery-ocp), MCP SDK. Package `clash3d` in `server/`.
- Web: React, TypeScript, Vite, three.js, web-ifc in `web/`.
- Run the server: see "Start both servers" in `README.md` (uvicorn on 8000, Vite on 5173).
- Tests: `uv run --directory server --locked pytest -q`, then `npm.cmd run build --prefix web` and `npm.cmd test --prefix web`.
- `/mcp` needs a link token (Bearer). Make one in the app with "Connect an agent".
- Architecture map: `docs/architecture/README.md`. `server/tests/test_docs_map.py` fails if a module, route or MCP tool is missing from it.
