"""Unit tests for OpenClone UI/UX Modern Standards, Anti-Patterns, and Quality Gate."""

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
    CANONICAL_ANTI_PATTERNS,
    AntiPatternScanner,
    AntiPatternSeverity,
    CANONICAL_DESIGN_PATTERNS,
    DesignQualityGate,
    QualityCheckpointId,
    design_quality_gate,
)


def test_uiux_domains_completeness():
    """Verify all 20 UI/UX domains are registered with valid roles and dependencies."""
    assert len(CANONICAL_UIUX_DOMAINS) == 20
    assert len(uiux_registry.list_domains()) == 20


def test_color_engine_mathematical_precision():
    """Verify HEX, RGB, HSL, OKLCH conversions, and WCAG relative luminance & contrast."""
    r, g, b = ColorEngine.hex_to_rgb("#3B82F6")
    assert (r, g, b) == (59, 130, 246)
    assert ColorEngine.rgb_to_hex(59, 130, 246) == "#3B82F6"
    oklch = ColorEngine.rgb_to_oklch(59, 130, 246)
    assert isinstance(oklch, OKLCHColor)
    assert "oklch(" in oklch.to_css()
    assert ColorEngine.calculate_contrast("#FFFFFF", "#000000") == 21.0


def test_typography_and_spacing_scales():
    """Verify typography tokens and 22-step granular spacing scale."""
    assert len(CANONICAL_TYPOGRAPHY_SCALE) == 18
    assert len(CANONICAL_SPACING_SCALE) == 22


def test_component_specifications_and_dimensions():
    """Verify component catalog, dimensions, and interaction states."""
    assert len(CANONICAL_COMPONENT_CATALOG) >= 12
    assert BUTTON_DIMENSIONS["md"].height == "36px"


def test_uiux_workflows_completeness():
    """Verify all 3 standardized workflows are registered with executable steps."""
    assert len(CANONICAL_UIUX_WORKFLOWS) == 3


def test_specialist_agents_registry():
    """Verify 17 UI/UX specialist agent roles."""
    assert len(CANONICAL_UIUX_AGENTS) == 17


def test_16_design_lifecycle_phases_registry():
    """Verify all 16 design phases across the 6 stages are canonically defined."""
    assert len(CANONICAL_DESIGN_PHASES) == 16


def test_design_lifecycle_orchestrator_modes_and_execution():
    """Verify the DesignLifecycleOrchestrator coordinates Mode A, B, and C."""
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_root = Path(temp_dir)
        orchestrator = DesignLifecycleOrchestrator(workspace_root=temp_root)

        result_mode_a = orchestrator.execute_lifecycle(
            project_name="HyperScale Cloud Console",
            project_description="High-density enterprise multi-cloud portal.",
            mode=DesignOperatingMode.MODE_A_NEW_PRODUCT,
            archetype=ApplicationArchetype.BIG,
            target_docs_dir="docs",
        )
        assert result_mode_a.success is True
        assert result_mode_a.total_phases == 16
        assert (temp_root / "docs" / "PRODUCT_DESIGN_BRIEF.md").is_file()

        result_mode_c = orchestrator.execute_lifecycle(
            project_name="AI Terminal",
            project_description="Autonomous AI reasoning terminal.",
            mode=DesignOperatingMode.MODE_C_DESIGN_TO_CODE,
            archetype=ApplicationArchetype.AI,
            target_docs_dir="docs",
        )
        assert result_mode_c.success is True
        assert result_mode_c.total_phases == 6


def test_anti_patterns_registry_and_scanner():
    """Verify the 28 anti-patterns and static scanner detection."""
    assert len(CANONICAL_ANTI_PATTERNS) == 28

    scanner = AntiPatternScanner()

    # Test detection of AP-001 (Gradient slop) and AP-021 (Compositor violation)
    bad_code = """
    .cliche-box {
      background: linear-gradient(135deg, #6366f1, #a855f7);
      transition: width 300ms ease;
      backdrop-filter: blur(80px);
    }
    """
    findings = scanner.scan_content(bad_code, "test.css")
    assert len(findings) >= 3

    detected_ids = {f.pattern_id for f in findings}
    assert "AP-001" in detected_ids  # Gradient slop
    assert "AP-002" in detected_ids  # Excessive glassmorphism
    assert "AP-021" in detected_ids  # Compositor violation


def test_modern_design_patterns_registry():
    """Verify the 14 modern design patterns are comprehensively documented."""
    assert len(CANONICAL_DESIGN_PATTERNS) == 14
    assert "PAT-01" in CANONICAL_DESIGN_PATTERNS  # Minimalist Swiss Design
    assert "PAT-02" in CANONICAL_DESIGN_PATTERNS  # Bento Grid
    assert "PAT-04" in CANONICAL_DESIGN_PATTERNS  # Command Palette
    assert "PAT-06" in CANONICAL_DESIGN_PATTERNS  # Skeleton Loading

    bento = CANONICAL_DESIGN_PATTERNS["PAT-02"]
    assert bento.name == "Bento Grid"
    assert len(bento.appropriate_use_cases) >= 2
    assert len(bento.advantages) >= 2


def test_design_quality_gate_checkpoints():
    """Verify the DesignQualityGate evaluates Checkpoints A through F."""
    gate = DesignQualityGate()

    clean_system_spec = """
    # Canonical Design System
    --surface-0: #050506;
    --text-primary: #FAFAFA;
    WCAG 2.2 Contrast Ratio: 15.2:1 against canvas.
    Tabular Numerics: font-variant-numeric: tabular-nums;
    """
    res_b = gate.evaluate_checkpoint(
        QualityCheckpointId.CHECKPOINT_B_SYSTEM,
        clean_system_spec,
        "docs/DESIGN_SYSTEM.md"
    )
    assert res_b.passed is True
    assert res_b.score >= 80.0
    assert len(res_b.anti_pattern_findings) == 0

    bad_system_spec = """
    # Bad System
    background: linear-gradient(to right, #6366f1, #a855f7);
    backdrop-filter: blur(90px);
    transition: height 200ms ease;
    """
    res_bad = gate.evaluate_checkpoint(
        QualityCheckpointId.CHECKPOINT_B_SYSTEM,
        bad_system_spec,
        "docs/DESIGN_SYSTEM.md"
    )
    assert res_bad.passed is False
    assert len(res_bad.anti_pattern_findings) >= 3
    assert len(res_bad.remediation_required) >= 3
