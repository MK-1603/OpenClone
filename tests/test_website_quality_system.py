"""Tests for Global Website Quality Engineering System."""
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from mcp.server import handle_jsonrpc
from src.openclone.uiux.website_quality import (
    BROWSER_MATRIX,
    EXECUTION_MODES,
    QUALITY_CATEGORIES,
    REPORT_FILENAMES,
    VIEWPORT_MATRIX,
    WebsiteQualityRegistry,
    discover_website_routes,
    run_website_audit,
)


def test_website_quality_registry_and_overrides():
    reg = WebsiteQualityRegistry(
        overrides={"L10": {"severity": "critical"}},
        suppressions={"GWQ-SCROLL-01": "Intentionally hidden in kiosk mode"},
    )
    rules = reg.list_rules()
    assert len(rules) >= 27
    assert reg.rules["L10"].priority == "P0"
    assert reg.rules["GWQ-SCROLL-01"].suppressed is True
    assert len(QUALITY_CATEGORIES) == 16
    assert len(VIEWPORT_MATRIX) == 7
    assert BROWSER_MATRIX == ["Chrome", "Edge", "Firefox", "Safari"]
    assert set(EXECUTION_MODES.keys()) == {"A", "B", "C", "D"}


def test_anvil_school_global_website_audit_and_10_reports(tmp_path: Path):
    anvil_dir = REPO_ROOT / "examples" / "anvil-school"
    inv = discover_website_routes(anvil_dir)
    assert inv["total_discovered"] >= 2
    assert inv["inspectable_count"] >= 2

    res = run_website_audit(anvil_dir, mode="A", threshold=90.0, out_dir=tmp_path)
    assert res["passed"] is True
    assert res["overall_score"] == 100.0
    assert res["routes_inspected"] >= 2
    assert res["shared_chrome_audit"]["has_scrollbar_policy"] is True
    assert res["priority_counts"]["P0"] == 0
    assert res["browser_audit_status"] == "audit NOT executed"
    assert len(res["reports_written"]) == 10
    for fname in REPORT_FILENAMES:
        assert (tmp_path / fname).exists()


def test_broken_site_defect_classification_and_mode_c_repair(tmp_path: Path):
    site = tmp_path / "site"
    site.mkdir()
    (site / "styles.css").write_text(
        ":root { --gutter: 16px; --nav-h: 64px; }\n"
        "html, body { width: 100%; overflow-x: clip; }\n",
        encoding="utf-8",
    )
    (site / "index.html").write_text(
        "<!doctype html>\n"
        "<html><head><title>Broken</title><link rel='stylesheet' href='styles.css'/></head>\n"
        "<body><h1>Home</h1><form><input type='text'/></form></body></html>\n",
        encoding="utf-8",
    )

    audit_a = run_website_audit(site, mode="A", threshold=90.0)
    assert audit_a["passed"] is False
    assert audit_a["priority_counts"]["P0"] >= 1
    assert any(d["affected_routes"] for d in audit_a["defects"])

    audit_c = run_website_audit(site, mode="C", threshold=90.0, max_iterations=5)
    assert len(audit_c["repair_history"]) == 1
    assert audit_c["repair_history"][0]["iterations_used"] <= 5


def test_mcp_audit_website_tool():
    resp = handle_jsonrpc({
        "jsonrpc": "2.0",
        "id": 99,
        "method": "tools/call",
        "params": {
            "name": "audit_website",
            "arguments": {"target": "examples/anvil-school", "mode": "A"},
        },
    })
    assert "result" in resp
    assert '"overall_score": 100.0' in resp["result"]["content"][0]["text"]
