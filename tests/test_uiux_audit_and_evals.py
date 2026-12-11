import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.uiux.auditors import ALL_SPECIALIZED_AUDITORS
from src.openclone.uiux.color_intelligence import ColorIntelligenceSystem
from src.openclone.uiux.gate import design_generation_gate
from src.openclone.uiux.premium_tokens import PremiumDesignTokenRegistry
from src.openclone.uiux.tokens import LAYOUT_EDGE_TOKENS, export_premium_css
import importlib.util


def _load_run_audit():
    spec = importlib.util.spec_from_file_location(
        "run_audit", REPO_ROOT / "skills" / "uiux-audit" / "scripts" / "run_audit.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.run_audit


def test_tokens_single_source_of_truth():
    css = PremiumDesignTokenRegistry.get_premium_css()
    assert css == export_premium_css()
    assert "--gutter:" in css
    assert "--nav-h:" in css
    assert LAYOUT_EDGE_TOKENS["--ui-overflow-x"] == "clip"


def test_auditor_count_and_apca():
    assert len(ALL_SPECIALIZED_AUDITORS) >= 20
    lc = abs(ColorIntelligenceSystem.apca_contrast("#fafafa", "#09090b"))
    assert lc >= 90.0


def test_design_generation_gate():
    bad = design_generation_gate.validate({"brief": "short"})
    assert bad["passed"] is False
    assert len(bad["missing_artifacts"]) >= 5

    good = design_generation_gate.validate({
        "brief": "A modern parent and admissions portal for Anvil Public Matriculation School.",
        "reference_sites": [
            {"name": "linear.app", "pattern": "hairline borders"},
            {"name": "stripe.com", "pattern": "12-col rhythm"},
            {"name": "vercel.com", "pattern": "kbd command palette"},
        ],
        "personas_and_plan": {"primary": "Prospective Parent", "tasks": ["Enquire", "Explore"]},
        "ascii_floorplan": "12-col desktop | 8-col tablet | 4-col mobile",
        "token_contrast_pairs": [
            {"name": "body", "fg": "#fafafa", "bg": "#09090b", "min_ratio": 4.5},
        ],
        "project_checklist": ["WCAG 2.2 AA", "44px touch targets", "prefers-reduced-motion"],
    })
    assert good["passed"] is True
    assert good["missing_artifacts"] == []
    assert good["contrast_failures"] == []


def test_ten_broken_evals_and_clean_reference():
    run_audit = _load_run_audit()
    evals_dir = REPO_ROOT / "skills" / "uiux-audit" / "evals"
    manifest = json.loads((evals_dir / "manifest.json").read_text(encoding="utf-8"))

    clean_res = run_audit(evals_dir / manifest["clean_reference"], threshold=90.0)
    assert clean_res["passed"] is True
    assert clean_res["critical_count"] == 0
    assert clean_res["score"] >= 90.0

    total_expected = 0
    total_detected = 0
    for case in manifest["cases"]:
        res = run_audit(evals_dir / case["file"], threshold=90.0)
        found_rules = {f["rule"] for f in res["findings"]}
        for exp in case["expected_rules"]:
            total_expected += 1
            if exp in found_rules:
                total_detected += 1
        assert res["passed"] is False

    detection_rate = total_detected / max(1, total_expected)
    assert detection_rate >= 0.95, f"Detection rate {detection_rate:.2%} < 95%"


def test_anvil_school_passes_evidence_audit():
    run_audit = _load_run_audit()
    res = run_audit(REPO_ROOT / "examples" / "anvil-school", threshold=90.0)
    assert res["critical_count"] == 0, res["findings"]
    assert res["score"] >= 90.0, res["findings"]
    assert res["passed"] is True


def test_repair_cycle_suppressions_trend_and_failure_handling(tmp_path: Path):
    from datetime import date
    from tools.run_audit import (
        run_audit,
        run_repair_cycle,
        run_lighthouse_median_of_3,
        update_trend_report,
    )

    # 1. Repair cycle on eval_04_unlabeled_form.html (stops at >=90 and 0 critical)
    eval_file = REPO_ROOT / "skills" / "uiux-audit" / "evals" / "eval_04_unlabeled_form.html"
    rep = run_repair_cycle(eval_file, threshold=90.0, max_iterations=5, write_changes=False)
    assert rep["stop_reason"] == "threshold_and_zero_critical_met"
    assert rep["iterations_used"] == 1
    assert rep["initial_score"] < 90.0
    assert rep["final_score"] >= 90.0

    # 2. Suppressions with reason + expiry + trend report
    sups = [
        {"rule": "unlabeled-form-control", "selector": "input, select, textarea", "reason": "Legacy widget", "expires": "2099-01-01"},
        {"rule": "img-missing-alt", "selector": "img", "reason": "Expired waiver", "expires": "2020-01-01"},
    ]
    res_sup = run_audit(eval_file, threshold=90.0, suppressions=sups, today=date(2026, 12, 7))
    assert res_sup["suppressed_count"] == 1
    assert res_sup["critical_count"] == 0
    assert len(res_sup["expired_suppressions"]) == 1
    t1 = update_trend_report(tmp_path, res_sup)
    assert t1["score_delta"] == 0.0
    res_clean = run_audit(REPO_ROOT / "skills" / "uiux-audit" / "evals" / "eval_clean_reference.html")
    t2 = update_trend_report(tmp_path, res_clean)
    assert t2["score_delta"] > 0.0

    # 3. Lighthouse median-of-3 with transient retry & explicit 'audit NOT executed' when absent
    calls = {"n": 0}
    def flaky_lh(url: str, timeout: int) -> float:
        calls["n"] += 1
        if calls["n"] == 2:
            raise TimeoutError("simulated timeout")
        return {1: 88.0, 3: 94.0, 4: 91.0}[calls["n"]]

    lh_ok = run_lighthouse_median_of_3("http://localhost", runner=flaky_lh, timeout_sec=5, max_retries=2)
    assert lh_ok["status"] == "VERIFIED"
    assert lh_ok["median_score"] == 91.0

    lh_absent = run_lighthouse_median_of_3("http://localhost", runner=None)
    assert lh_absent["status"] == "audit NOT executed"


def test_catalog_validation_wrong_fixes_ban_and_anvil_school():
    from tools.validate_catalog import validate_catalog
    from tools.run_audit import _load_banned_wrong_fixes, run_audit

    errors = validate_catalog()
    assert errors == [], f"Catalog validation failed: {errors}"

    banned = _load_banned_wrong_fixes()
    assert "overflow-x: hidden" in banned
    assert "outline: none" in banned
    assert "user-scalable=no" in banned

    anvil_res = run_audit(REPO_ROOT / "examples" / "anvil-school", threshold=90.0)
    assert anvil_res["passed"] is True
    assert anvil_res["critical_count"] == 0
    assert anvil_res["score"] >= 90.0
