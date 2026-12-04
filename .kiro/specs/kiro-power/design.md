# Design: Kiro Power

## Files
- `powers/3dclash/plugin.json`: manifest and activation keywords (Agent Plugins format).
- `powers/3dclash/mcp.json`: the `3dclash` server, URL and Bearer token from the environment.
- `powers/3dclash/skills/fix-clashes/SKILL.md`: the steps Kiro follows.
- `powers/3dclash/dev.kiro/POWER.md`: setup and overview.

## Flow
Kiro lists clashes, reads one, suggests up to three edits, sends each to a `check_*` tool, reads the result, and shows only edits that passed. Applying uses `apply_fix` or `apply_edit` after user approval.

## Decisions
- Kiro is the AI. The skill avoids `propose_fixes`, `plan_fixes_together` and `triage`, which call the server's own model and need its key.
- The server mounts `/mcp` on port 8000 and requires a link token. Vite on 5173 does not proxy it.
- `server/tests/test_power_package.py` checks the manifest, the `mcp.json` placeholders and that every tool the skill names exists.
