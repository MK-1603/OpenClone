import json
from pathlib import Path
import subprocess
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from mcp.server import handle_jsonrpc
from tools.build_adapters import TIER_LIMITS, render_all_outputs
from tools.check_adapters import check_adapters


def _ensure_dist_built() -> None:
    outputs = render_all_outputs(REPO_ROOT)
    for path, content in outputs.items():
        if path.parent.name == "dist" and not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content.replace("\r\n", "\n"), encoding="utf-8", newline="\n")


def test_zero_adapter_drift():
    _ensure_dist_built()
    assert check_adapters(REPO_ROOT) == []


def test_adapter_snapshots_tiers_lf_and_frontmatter():
    _ensure_dist_built()
    outputs = render_all_outputs(REPO_ROOT)
    for path, content in outputs.items():
        raw = path.read_bytes()
        assert b"\r\n" not in raw, f"CRLF found in {path}"
        assert " ria-hidden" not in content and "\transform" not in content
        if path.name in ("system-prompt.lite.txt", "custom-gpt-instructions.txt", "copilot-instructions.md"):
            assert len(content.encode("utf-8")) <= TIER_LIMITS["lite"], f"{path} exceeded lite budget"
        if path.name == "uiux.md" and ".windsurf" in str(path):
            assert len(content) <= 12000
        if path.suffix in (".md", ".mdc") and path.name not in ("copilot-instructions.md", "claude-project-instructions.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md", "CONVENTIONS.md", "09-failure-catalog.md", "CATALOG_RULES_RUBRIC.md", "MANUAL_REVIEW_CHECKLIST.md") and "ui-ux-mistake-debugger" not in str(path):
            # Universal behavior rules present in adapters
            assert "--gutter" in content and "--nav-h" in content
            assert "overflow-x: clip" in content
            assert "prefers-reduced-motion" in content

    # Verify frontmatter on scoped adapters
    for scoped in (
        REPO_ROOT / ".claude" / "skills" / "uiux-engineering" / "SKILL.md",
        REPO_ROOT / ".cursor" / "rules" / "uiux.mdc",
        REPO_ROOT / ".windsurf" / "rules" / "uiux.md",
        REPO_ROOT / ".github" / "instructions" / "uiux.instructions.md",
    ):
        txt = scoped.read_text(encoding="utf-8")
        assert txt.startswith("---\n")
        assert txt.find("\n---\n", 4) != -1


def test_mcp_server_five_tools():
    list_resp = handle_jsonrpc({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
    names = {t["name"] for t in list_resp["result"]["tools"]}
    assert names == {"audit_page", "audit_website", "check_contrast", "generate_floorplan", "validate_tokens", "list_findings"}

    c_resp = handle_jsonrpc({
        "jsonrpc": "2.0", "id": 2, "method": "tools/call",
        "params": {"name": "check_contrast", "arguments": {"fg_hex": "#fafafa", "bg_hex": "#09090b"}},
    })
    c_data = json.loads(c_resp["result"]["content"][0]["text"])
    assert c_data["passes_aa_normal"] is True

    t_resp = handle_jsonrpc({
        "jsonrpc": "2.0", "id": 3, "method": "tools/call",
        "params": {"name": "validate_tokens", "arguments": {}},
    })
    t_data = json.loads(t_resp["result"]["content"][0]["text"])
    assert t_data["valid"] is True

    a_resp = handle_jsonrpc({
        "jsonrpc": "2.0", "id": 4, "method": "tools/call",
        "params": {"name": "audit_page", "arguments": {"target": str(REPO_ROOT / "examples" / "anvil-school")}},
    })
    a_data = json.loads(a_resp["result"]["content"][0]["text"])
    assert a_data["passed"] is True
    assert a_data["score"] >= 90.0
