"""Unit tests for OpenClone UI/UX Engineering Intelligence System (UEIS) & Design Lifecycle."""

import pytest
from pathlib import Path
import tempfile
from src.openclone.engineering.methodology.models import ApplicationArchetype
from src.openclone.uiux import (
    uiux_registry,
    CANONICAL_UIUX_DOMAINS,
    UIUXDomainId,
    ColorEngine,
    OKLCHColor,
    CANONICAL_TYPOGRAPHY_SCALE,
    CANONICAL_SPACING_SCALE,
    BUTTON_DIMENSIONS,
    CANONICAL_COMPONENT_CATALOG,
    CANONICAL_UIUX_WORKFLOWS,
    UIUXWorkflowType,
    CANONICAL_UIUX_AGENTS,
    UIUXQualityAuditor,
    QualitySeverity,
    CANONICAL_DESIGN_PHASES,
    DesignPhaseId,
    DesignStageId,
    PhaseExecutionStatus,
    DesignOperatingMode,
    DesignLifecycleOrchestrator,
    DesignDeliverablesGenerator,
    DesignDeliverableContext,
)


def test_uiux_domains_completeness():
    """Verify all 20 UI/UX domains are registered with valid roles and dependencies."""
    assert len(CANONICAL_UIUX_DOMAINS) == 20
    assert len(uiux_registry.list_domains()) == 20

    for domain_id, defn in CANONICAL_UIUX_DOMAINS.items():
        assert defn.domain_id == domain_id
        assert len(defn.title) > 0
        assert len(defn.lead_role) > 0
        assert len(defn.responsibilities) >= 2
        assert len(defn.inputs) >= 1
        assert len(defn.outputs) >= 1
        assert len(defn.skills) >= 1


def test_color_engine_mathematical_precision():
    """Verify HEX, RGB, HSL, OKLCH conversions, and WCAG relative luminance & contrast."""
    r, g, b = ColorEngine.hex_to_rgb("#3B82F6")
    assert (r, g, b) == (59, 130, 246)

    assert ColorEngine.rgb_to_hex(59, 130, 246) == "#3B82F6"

    h, s, l = ColorEngine.rgb_to_hsl(59, 130, 246)
    assert 215.0 <= h <= 220.0

    oklch = ColorEngine.rgb_to_oklch(59, 130, 246)
    assert isinstance(oklch, OKLCHColor)
    assert "oklch(" in oklch.to_css()

    contrast = ColorEngine.calculate_contrast("#FFFFFF", "#000000")
    assert contrast == 21.0


def test_typography_and_spacing_scales():
    """Verify typography tokens and 22-step granular spacing scale."""
    assert len(CANONICAL_TYPOGRAPHY_SCALE) == 18
    assert "display-xl" in CANONICAL_TYPOGRAPHY_SCALE
    assert "code-text" in CANONICAL_TYPOGRAPHY_SCALE

    h1_token = CANONICAL_TYPOGRAPHY_SCALE["heading-h1"]
    assert h1_token.font_size_px == 32
    assert h1_token.letter_spacing_em == -0.02

    assert len(CANONICAL_SPACING_SCALE) == 22
    for step in [0, 1, 2, 4, 8, 16, 24, 32, 48, 64, 128]:
        assert step in CANONICAL_SPACING_SCALE


def test_component_specifications_and_dimensions():
    """Verify component catalog, dimensions, and interaction states."""
    assert len(CANONICAL_COMPONENT_CATALOG) >= 12
    assert "Button" in CANONICAL_COMPONENT_CATALOG
    assert "CommandPalette" in CANONICAL_COMPONENT_CATALOG

    btn_spec = CANONICAL_COMPONENT_CATALOG["Button"]
    assert len(btn_spec.supported_states) == 7
    assert BUTTON_DIMENSIONS["md"].height == "36px"


def test_uiux_workflows_completeness():
    """Verify all 3 standardized workflows are registered with executable steps."""
    assert len(CANONICAL_UIUX_WORKFLOWS) == 3
    for wf_type, wf in CANONICAL_UIUX_WORKFLOWS.items():
        assert wf.workflow_id == wf_type
        assert len(wf.steps) >= 5


def test_specialist_agents_registry():
    """Verify 17 UI/UX specialist agent roles."""
    assert len(CANONICAL_UIUX_AGENTS) == 17
    assert "@agent:uiux-principal-architect" in CANONICAL_UIUX_AGENTS
    assert "@agent:typography-specialist" in CANONICAL_UIUX_AGENTS


def test_quality_auditor_detections():
    """Verify UIUXQualityAuditor catches AI slop, compositor violations, and spacing errors."""
    auditor = UIUXQualityAuditor()
    clean_css = """
    .btn-tactile {
      display: inline-flex;
      height: 36px;
      padding: 6px 14px;
      margin: 8px;
      border-radius: 8px;
      background: #FAFAFA;
      color: #09090B;
      transition: transform 120ms ease;
    }
    .btn-tactile:focus-visible {
      outline: 2px solid #3B82F6;
      outline-offset: 2px;
    }
    """
    clean_score = auditor.audit_css_content(clean_css)
    assert clean_score.passed is True

    sloppy_css = """
    .ai-card {
      backdrop-filter: blur(80px);
      background: linear-gradient(to right, #6366f1, #a855f7);
      transition: height 300ms ease;
      margin: 17px;
      outline: none;
    }
    """
    sloppy_score = auditor.audit_css_content(sloppy_css)
    assert sloppy_score.passed is False
    assert len(sloppy_score.findings) >= 4


def test_16_design_lifecycle_phases_registry():
    """Verify all 16 design phases across the 6 stages are canonically defined."""
    assert len(CANONICAL_DESIGN_PHASES) == 16

    # Verify all 6 stages are represented
    stages_found = {p.stage_id for p in CANONICAL_DESIGN_PHASES.values()}
    assert len(stages_found) == 6
    assert DesignStageId.STAGE_01_DISCOVERY_RESEARCH in stages_found
    assert DesignStageId.STAGE_02_UX_PLANNING in stages_found
    assert DesignStageId.STAGE_03_STRUCTURAL_DESIGN in stages_found
    assert DesignStageId.STAGE_04_VISUAL_DESIGN in stages_found
    assert DesignStageId.STAGE_05_VALIDATION in stages_found
    assert DesignStageId.STAGE_06_HANDOFF in stages_found

    # Verify phase deliverables mapping
    for phase_id, defn in CANONICAL_DESIGN_PHASES.items():
        assert defn.phase_id == phase_id
        assert defn.phase_number in range(1, 17)
        assert defn.deliverable_file.endswith(".md")
        assert len(defn.responsibilities) >= 3
        assert len(defn.acceptance_criteria) >= 2


def test_design_lifecycle_orchestrator_modes_and_execution():
    """Verify the DesignLifecycleOrchestrator coordinates Mode A, B, and C."""
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_root = Path(temp_dir)
        orchestrator = DesignLifecycleOrchestrator(workspace_root=temp_root)

        # Test Mode A: Complete 16-phase lifecycle
        result_mode_a = orchestrator.execute_lifecycle(
            project_name="HyperScale Cloud Console",
            project_description="High-density enterprise multi-cloud orchestration and observability portal.",
            mode=DesignOperatingMode.MODE_A_NEW_PRODUCT,
            archetype=ApplicationArchetype.BIG,
            target_docs_dir="docs",
        )
        assert result_mode_a.success is True
        assert result_mode_a.total_phases == 16
        assert result_mode_a.completed_phases == 16
        assert len(result_mode_a.generated_deliverables) == 16
        assert (temp_root / "docs" / "PRODUCT_DESIGN_BRIEF.md").is_file()
        assert (temp_root / "docs" / "DESIGN_SYSTEM.md").is_file()
        assert (temp_root / "docs" / "DESIGN_HANDOFF_PACKAGE.md").is_file()

        # Test Mode C: Fast design-to-code
        result_mode_c = orchestrator.execute_lifecycle(
            project_name="AI Agent Swarm Terminal",
            project_description="Autonomous AI reasoning and tool-calling terminal.",
            mode=DesignOperatingMode.MODE_C_DESIGN_TO_CODE,
            archetype=ApplicationArchetype.AI,
            target_docs_dir="docs",
        )
        assert result_mode_c.success is True
        assert result_mode_c.total_phases == 6
        assert result_mode_c.completed_phases == 6
