# Requirements: Kiro Power

## Introduction
A Kiro user can fix clashes in IFC and STEP models from Kiro chat. Kiro suggests edits, and the 3DClash server proves each one.

## Requirements

1. WHEN a user imports `powers/3dclash` into Kiro THE SYSTEM SHALL register a `3dclash` MCP server from `CLASH3D_MCP_URL` and `CLASH3D_TOKEN`, with no secret stored in the repository.
2. WHEN a user mentions clashes, clearance or IFC or STEP models THE SYSTEM SHALL activate the power through its keywords.
3. WHEN Kiro suggests an edit THE SYSTEM SHALL check it with a server tool before showing it to the user.
4. WHEN a check fails THE SYSTEM SHALL give Kiro the failure reason so it can try a different edit.
5. WHEN a user has not approved an edit THE SYSTEM SHALL NOT apply it.
6. WHEN an approved edit is kept THE SYSTEM SHALL check it again on the server before the model changes.
7. WHEN the server returns 401 THE SYSTEM SHALL tell the user to make a new link instead of guessing a token.
8. THE SYSTEM SHALL name only tools that exist in `server/clash3d/mcp_server.py`.
