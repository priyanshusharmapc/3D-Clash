---
inclusion: always
---
# Structure

- `server/`, `web/`: the working core (loader, geometry check, fix loop, MCP, viewer). `template/README.md` maps it to the planned template layout.
- `apps/building/`: IFC app config (rules, demo, samples).
- `apps/machine/`: STEP app config (rules, demo, samples).
- `powers/3dclash/`: the Kiro Power (plugin.json, mcp.json, skills, dev.kiro).
- `samples/`: synthetic demo models. Never edit them.
- `.kiro/`: steering, specs, hooks, agents, settings. Always tracked in git.
