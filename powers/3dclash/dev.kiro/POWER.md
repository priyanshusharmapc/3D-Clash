# 3DClash power

Fix clashes in building (IFC) and machine (STEP) models from Kiro chat. Kiro suggests the edits. The 3DClash server proves each one with geometry: the clash is gone, the required gap remains, and nothing new is hit.

## Setup

1. Run 3DClash (see the repository README) and open it in a browser at http://127.0.0.1:5173.
2. Choose **Connect an agent**, then **Make a link for this session**.
3. Set the two values it shows, in the environment Kiro runs in:

```powershell
$env:CLASH3D_MCP_URL = "http://127.0.0.1:8000/mcp"
$env:CLASH3D_TOKEN   = "<token from the dialog>"
```

Vite does not proxy `/mcp`, so use port 8000, not 5173.

4. In Kiro, import this power from GitHub: `https://github.com/priyanshusharmapc/3D-Clash/tree/main/powers/3dclash`.

## Try it

> Open the Northbank models and fix the clash between the supply duct and the beam.

Samples: `samples/Northbank-*.ifc` (building) and `samples/PC-03-Palletising-Cell-Rev*.step` (machine).

## Tools

The server exposes about 40 tools. The skill uses these: `get_session`, `list_models`, `open_models`, `detect_clashes`, `list_clashes`, `get_clash`, `measure_clash`, `get_clash_images`, `describe_element`, `check_move`, `check_offset`, `check_route`, `check_resize`, `check_edit`, `apply_fix`, `apply_edit`, `undo_edit`, `generate_report`, `export_models`.
