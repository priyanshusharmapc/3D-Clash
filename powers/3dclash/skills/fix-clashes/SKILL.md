---
name: fix-clashes
description: Find clashes in the open IFC or STEP models and fix them with edits proven by geometry
---

# Fix clashes with 3DClash

Follow `dev.kiro/steering/conventions.md` throughout.

## Step 1: Check the connection

Call `get_session`. It shows what the person has open. If the call fails, ask them to confirm `CLASH3D_MCP_URL` and
`CLASH3D_MCP_TOKEN` (see the power overview) and to refresh the pairing token in the web app.

## Step 2: Open models

If nothing is open, call `list_models`, then `open_models` with the names the person wants. STEP files convert to IFC
on opening and the first conversion takes longer.

## Step 3: Detect and list clashes

Call `detect_clashes` (it takes an optional `tolerance_mm`), then `report_summary` and `list_clashes`. Give the person
the count and the few that matter most. For a large list, call `triage` to sort real clashes from by-design ones, and
`find_patterns` or `find_root_causes` to group them.

## Step 4: Understand one clash

For the clash in question call `get_clash`, `measure_clash` and `get_clash_images`. Use `show_clash` so the person's
3D view follows. Use `describe_element`, `find_elements` and `find_openings` when you need an element's class, size
or a nearby opening (a duct can pass through an existing opening instead of moving).

## Step 5: Propose and check edits

Choose up to three edits yourself and check each one:

- `check_move`: move elements by `delta_m`
- `check_offset`: lift or drop a run between two points, with bends
- `check_route`: reroute a run in steps
- `check_resize`: shrink a part over a span
- `check_penetration` and `check_seat`: pipes through hosts, items on supports

A check returns whether the clash is gone, the clearance and anything new that is hit. If an edit fails, read why and
try a different edit. Alternatively call `propose_fixes` to let the server's own model propose and verify options
(this uses the server's AI key and counts against its caps).

## Step 6: Present, then apply

Show only edits that passed, with the measured clearance and the parts checked. Ask which to keep. Then call
`apply_fix` (for a numbered option from `propose_fixes`) or `apply_edit` (for your own checked edit). Use `undo_edit`
if the person changes their mind.

## Step 7: Hand off

When the person is done, call `generate_report` (scope `combined`, `team` or `model`) and `export_models`. Remind them
the edits are only in server memory until exported.
