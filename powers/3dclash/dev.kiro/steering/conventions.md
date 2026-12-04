# 3DClash conventions

- **Geometry decides, not you.** Never tell the person a fix works until a check tool (`check_move`, `check_offset`,
  `check_route`, `check_resize`, `check_penetration`, `check_seat`, `check_edit`) has returned a pass for it. Quote
  the measured gap from the result.
- **Keep nothing without consent.** `apply_fix`, `apply_plan`, `apply_edit` and `edit_property` change the model on
  the server. Call them only after the person says to keep that option.
- **Edits are in memory.** Accepted edits live in the server process until exported with `export_models`. A server
  restart or an expired pairing token loses them. Offer to export after a series of fixes.
- **Units.** Tool distances are in metres (`delta_m`, `dz_m`, `split_m`). Reports and clearances are quoted in
  millimetres. Convert carefully.
- **Failures carry a reason.** When a check fails, read what it hit and try a different edit. Do not repeat the same
  edit with a smaller number.
- **Caps apply.** A public server limits proposals, chats and agent calls per visitor. If a tool reports a cap,
  tell the person and stop instead of retrying.
- **Never print the token.** `CLASH3D_MCP_TOKEN` is a credential for the person's open session.
