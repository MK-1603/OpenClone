"""Tests for ColorIntelligenceSystem and UniversalDesignEngineeringSystem."""
from __future__ import annotations

from pathlib import Path

from src.openclone.uiux.color_intelligence import ColorIntelligenceSystem
from src.openclone.uiux.design_system import UniversalDesignEngineeringSystem


def test_color_scale_and_wcag_contrast_validation():
    scale = ColorIntelligenceSystem.generate_scale("#0ea5e9")
    assert set(scale.keys()) == {"50", "100", "200", "300", "400", "500", "600", "700", "800", "900", "950"}

    good = ColorIntelligenceSystem.validate_pair("white_on_obsidian", "#fafafa", "#09090b")
    assert good.passes_aa_normal is True
    assert good.passes_aaa_normal is True

    bad = ColorIntelligenceSystem.validate_pair("white_on_white", "#ffffff", "#f5f5f5")
    assert bad.passes_aa_normal is False
    assert bad.issue is not None

    cvd = ColorIntelligenceSystem.simulate_cvd("#0ea5e9", "deuteranopia")
    assert cvd.startswith("#") and len(cvd) == 7


def test_universal_design_system_themes_floorplan_and_qa():
    repo_root = Path(__file__).resolve().parents[1]
    sys_eng = UniversalDesignEngineeringSystem(repo_root)

    themes = sys_eng.audit_all_themes()
    assert themes["themes_checked"] == 3
    assert themes["all_wcag_aa_compliant"] is True

    bp = sys_eng.generate_application_floorplan("DemoApp", "Build SaaS dashboard", "SaaS Application")
    assert bp["status"] == "VALIDATED"

    qa = sys_eng.run_design_qa()
    assert qa["passed"] is True
    assert qa["themes_wcag_aa"] is True
    assert qa["css_color_audit"]["passed"] is True
    assert qa["css_color_audit"]["theme_blocks_audited"] == 3
    assert qa["audited_pipeline"]["auditors_count"] >= 20
    assert qa["audited_pipeline"]["passed"] is True
    assert qa["skills_integrated"] == 9
    assert qa["missing_files"] == []


def test_all_7_auditor_agents_prompt_selection_context_and_feedback(tmp_path: Path):
    from src.openclone.uiux.auditors import (
        ALL_SPECIALIZED_AUDITORS,
        run_audited_uiux_build_pipeline,
        select_uiux_skills_for_prompt,
    )
    from src.openclone.workforce.specialist_catalog import SpecialistCatalog

    catalog = SpecialistCatalog()
    for aud_cls in ALL_SPECIALIZED_AUDITORS:
        tmpl = catalog.get_template(aud_cls.agent_id)
        assert tmpl is not None, f"Missing specialist agent {aud_cls.agent_id}"

    cli_plan = select_uiux_skills_for_prompt("Build a cli-only backend tool")
    assert cli_plan["ui_required"] is False
    assert cli_plan["selected_skills"] == []

    dash_plan = select_uiux_skills_for_prompt(
        "Build a SaaS dashboard with interactive motion",
        user_preferences={"theme": "editorial-light", "morphism": "swiss"},
    )
    assert dash_plan["ui_required"] is True
    assert "frontend-engineering" in dash_plan["selected_skills"]
    assert "motion-design" in dash_plan["selected_skills"]
    assert dash_plan["theme"] == "editorial-light"

    # Run twice with broken CSS/HTML to verify Context Engineering & Feedback Loop proposals
    for _ in range(2):
        res = run_audited_uiux_build_pipeline(
            prompt="Build dashboard",
            css_text="body { color: #000; }",
            html_text="<div>No landmarks</div>",
            workspace_root=tmp_path,
        )
    assert res["passed"] is False
    assert res["context_snapshot"]["used_tokens"] > 0
    assert res["feedback_metrics"]["total_executions"] >= 14
    assert len(res["feedback_proposals"]) >= 1
