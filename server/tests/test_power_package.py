"""The Kiro Power and the app configs: valid files, no secrets, and only real MCP tools."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
POWER = ROOT / "powers" / "3dclash"
MCP_SRC = (ROOT / "server" / "clash3d" / "mcp_server.py").read_text(encoding="utf-8")


def _json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_plugin_manifest():
    m = _json(POWER / "plugin.json")
    assert m["name"] == "3dclash" and re.fullmatch(r"\d+\.\d+\.\d+", m["version"])
    assert m["description"] and m["author"]["name"] and "clash" in m["keywords"]


def test_mcp_json_uses_environment_placeholders():
    text = (POWER / "mcp.json").read_text(encoding="utf-8")
    server = _json(POWER / "mcp.json")["mcpServers"]["3dclash"]
    assert server["url"] == "${CLASH3D_MCP_URL}"
    assert server["headers"]["Authorization"] == "Bearer ${CLASH3D_TOKEN}"
    assert "http://" not in text and "https://" not in text.replace("https://agent-plugins.org", "")


def _skill_tools() -> set[str]:
    text = (POWER / "skills" / "fix-clashes" / "SKILL.md").read_text(encoding="utf-8")
    return set(re.findall(r"`([a-z]+(?:_[a-z]+)+)`", text))


def test_skill_has_frontmatter():
    text = (POWER / "skills" / "fix-clashes" / "SKILL.md").read_text(encoding="utf-8")
    assert text.startswith("---\nname: fix-clashes\ndescription: ")


def test_skill_names_only_real_tools():
    tools = _skill_tools()
    assert {"check_move", "apply_edit", "list_clashes"} <= tools
    for name in tools:
        assert re.search(rf"^\s+def {name}\(", MCP_SRC, re.M), f"{name} is not an MCP tool"


def test_skill_avoids_server_side_ai_tools():
    text = (POWER / "skills" / "fix-clashes" / "SKILL.md").read_text(encoding="utf-8")
    assert "Do not use `propose_fixes`" in text


def test_app_configs_point_at_real_samples():
    for app in ("building", "machine"):
        cfg = _json(ROOT / "apps" / app / "app.json")
        for rel in cfg["models"] + cfg["revision_models"]:
            assert (ROOT / rel).is_file(), rel
