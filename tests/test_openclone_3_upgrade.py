"""Tests for OpenClone 3.0.0 upgrade, MK Framework selector, integration status & acceptance."""
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import src.openclone as openclone
from mcp.server import handle_jsonrpc
from src.openclone.engineering.mk_framework import MKFrameworkBridge
from src.openclone.integrations.status import IntegrationStatus, classify_integration_health
from src.openclone.uiux.website_quality import run_website_audit


def test_openclone_3_version_synchronization():
    expected_ver = (REPO_ROOT / "VERSION").read_text(encoding="utf-8").strip()
    assert expected_ver in ("1.0.0", "3.0.0", "3.0.1")
    assert openclone.__version__ == expected_ver
    for rel in (
        "openclone.manifest.json",
        "plugin.json",
        ".claude-plugin/plugin.json",
        ".codex-plugin/plugin.json",
    ):
        data = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
        assert data["version"] == expected_ver, f"{rel} has version {data['version']}"

    init_resp = handle_jsonrpc({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
    assert init_resp["result"]["serverInfo"]["version"] == expected_ver


def test_mk_framework_adaptive_methodology_and_boundary():
    mk = MKFrameworkBridge(REPO_ROOT)
    hc = mk.select_methodology(domain="healthcare", concept="web_app", compliance_level="high")
    assert "Spiral" in hc["practices"] and "Waterfall" in hc["practices"]

    emb = mk.select_methodology(domain="iot", concept="embedded", compliance_level="standard")
    assert "Iterative" in emb["practices"]

    small = mk.select_methodology(domain="education", concept="web_app", team_size=2)
    assert "Kanban" in small["practices"]

    saas = mk.select_methodology(domain="enterprise", concept="saas", team_size=6)
    assert "Agile" in saas["practices"] and "DevOps" in saas["practices"]

    boundary = mk.integration_boundary()
    assert boundary["bridge_status"] == "IMPLEMENTED"
    assert boundary["external_mk_spec_bundled"] is False


def test_integration_status_taxonomy():
    cfg = classify_integration_health(installed=True, configured=True, connected=False, reason="Missing API key")
    assert cfg["status"] == IntegrationStatus.CONFIGURED.value
    assert cfg["verified"] is False

    ver = classify_integration_health(installed=True, configured=True, connected=True, operational=True, verified=True)
    assert ver["status"] == IntegrationStatus.VERIFIED.value


def test_anvil_school_acceptance_under_openclone_3():
    res = run_website_audit(REPO_ROOT / "examples" / "anvil-school", mode="A", threshold=90.0)
    assert res["passed"] is True
    assert res["overall_score"] == 100.0
    assert res["routes_inspected"] == 5
    assert res["priority_counts"]["P0"] == 0
