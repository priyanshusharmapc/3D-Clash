---
name: fix-clashes
description: Find clashes between parts of an IFC or STEP model and fix them with edits that the 3DClash geometry check proves. Use when the user asks about clashes, collisions, clearance, or moving a duct, pipe, tray, bracket or guard out of the way.
---

# Fix clashes with 3DClash

You propose the edits. The 3DClash server proves them. You never decide that a fix is good: the geometry check does.

All lengths are in metres and axes are Z up, the same as the tools.

## Before you start

The tools need `CLASH3D_MCP_URL` and `CLASH3D_TOKEN` in the environment. Both come from 3DClash: open the app, choose **Connect an agent**, then **Make a link for this session**. If a tool call returns 401, ask the user for a new link. Do not guess a token.

## Steps

1. Call `get_session`, then `list_models`. Open what the user named with `open_models`.
2. Call `detect_clashes`, then `list_clashes`. Report the count and the worst few.
3. For the clash asked about, call `get_clash`, `measure_clash`, and `get_clash_images` if you need to see it. Use `describe_element` on both parts. Note which part is structure (stays) and which is a service or accessory (moves).
4. Suggest up to three edits. Prefer the smallest change that clears the other part by the required gap, and touch the fewest parts.
   - Straight move: `check_move`.
   - Raise or lower the middle of a duct, pipe or tray with bends: `check_offset`.
   - Go round on several axes: `check_route`.
   - Shorten or reshape: `check_resize`, `check_edit`.
   Pass `obstacle` so the check also measures the gap to the part you are avoiding.
5. Read each result. If it fails, read the `reason` and the part it hit, then try a different edit. Stop after three failed rounds and say so.
6. Show the user only edits that passed. For each, give the edit, the measured clearance from the tool result, and how many parts were checked. Never quote a number that did not come from a tool.
7. Keep a fix only when the user says so. Then call `apply_fix` (for a numbered option) or `apply_edit`. The server checks it again before it changes the model.
8. After keeping, offer `undo_edit`, `generate_report`, or `export_models`.

## Rules

- Never apply an edit the user has not approved.
- Never report a clash as fixed unless the check passed.
- Do not use `propose_fixes`, `plan_fixes_together` or `triage`. They call a separate AI on the server and need its key. You are the AI here.
- Do not edit sample model files on disk. All edits live in the server session until exported.
