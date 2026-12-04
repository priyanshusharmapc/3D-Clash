# 3DClash

3DClash finds clashes between 3D models (IFC buildings, STEP machines) and fixes them with edits that a geometry
check proves: the clash is gone, the required gap is kept, and nothing new is hit.

This power connects Kiro to a running 3DClash server. In this setup Kiro's own model does the thinking (it reads the
clash, chooses edits and calls the check tools), so the server needs no AI key for that work.

## What you need

1. A running 3DClash server: local (see the repository README) or deployed on Modal (skill `deploy-to-modal`).
2. A pairing token. Open the 3DClash web app, open the models you want to work on, choose **Connect an agent**, and
   copy the token.
3. Two environment variables, set before Kiro starts:
   - `CLASH3D_MCP_URL`: the server's MCP address, for example `http://127.0.0.1:8000/mcp` or
     `https://<your-app>.modal.run/mcp`.
   - `CLASH3D_MCP_TOKEN`: the pairing token. It lasts 12 hours after its last use, and a server restart ends it.

## Where to start

Ask Kiro to "check the open models for clashes" or "fix clash 3". The `fix-clashes` skill walks through it. To put
the server on the web, use the `deploy-to-modal` skill.

Read `steering/conventions.md` before applying any fix.
