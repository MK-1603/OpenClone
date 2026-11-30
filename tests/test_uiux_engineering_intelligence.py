"""Comprehensive unit tests for OpenClone UI/UX Engineering Intelligence System v2.0."""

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
    UIState,
    CANONICAL_UI_STATES,
    AIUXSpecification,
    CANONICAL_CHART_SPECS,
    TargetPlatform,
    CANONICAL_PLATFORM_SPECS,
    PostLaunchUXIntelligenceEngine,
    UXInteractionTelemetry,
    UXIssueCategory,
)


def test_uiux_domains_v2_completeness():
    """Verify all 20 UI/UX domains under v2.0 taxonomy are registered."""
    assert len(CANONICAL_UIUX_DOMAINS) == 20
    assert len(uiux_registry.list_domains()) == 20

    # Test key v2.0 domains
    assert UIUXDomainId.D01_DESIGN_STRATEGY in CANONICAL_UIUX_DOMAINS
    assert UIUXDomainId.D15_AI_UX_ENGINEERING in CANONICAL_UIUX_DOMAINS
    assert UIUXDomainId.D16_DATA_VISUALIZATION in CANONICAL_UIUX_DOMAINS
    assert UIUXDomainId.D17_PLATFORM_SPECIFIC_UX in CANONICAL_UIUX_DOMAINS
    assert UIUXDomainId.D19_DESIGN_OPERATIONS in CANONICAL_UIUX_DOMAINS
    assert UIUXDomainId.D20_UX_ANALYTICS in CANONICAL_UIUX_DOMAINS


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


def test_complete_15_ui_states():
    """Verify the 15 canonical operational UI states."""
    assert len(CANONICAL_UI_STATES) == 15
    assert len(uiux_registry.list_ui_states()) == 15

    for state in [
        UIState.DEFAULT, UIState.HOVER, UIState.FOCUS, UIState.ACTIVE,
        UIState.SELECTED, UIState.DISABLED, UIState.LOADING, UIState.SKELETON,
        UIState.EMPTY, UIState.ERROR, UIState.SUCCESS, UIState.VALIDATION,
        UIState.OFFLINE, UIState.PERMISSION_DENIED, UIState.PARTIAL_DATA,
    ]:
        assert state in CANONICAL_UI_STATES
        spec = CANONICAL_UI_STATES[state]
        assert len(spec.description) > 0
        assert len(spec.visual_feedback) > 0
        assert len(spec.accessibility_requirement) > 0


def test_specialized_engineering_systems():
    """Verify AI UX, Data Visualization, and Platform-specific specs."""
    # AI UX
    ai_spec = uiux_registry.ai_ux
    assert ai_spec.token_latency_badge is True
    assert ai_spec.human_in_the_loop_approval is True

    # Data Visualization
    assert "sparkline" in CANONICAL_CHART_SPECS
    assert "time-series" in CANONICAL_CHART_SPECS
    assert CANONICAL_CHART_SPECS["sparkline"].tabular_numerics is True

    # Platform UX
    assert TargetPlatform.WEB in CANONICAL_PLATFORM_SPECS
    assert TargetPlatform.IOS in CANONICAL_PLATFORM_SPECS
    assert TargetPlatform.ANDROID in CANONICAL_PLATFORM_SPECS
    assert CANONICAL_PLATFORM_SPECS[TargetPlatform.IOS].safe_area_insets is True


def test_post_launch_ux_analytics_engine():
    """Verify continuous optimization proposals from telemetry."""
    engine = PostLaunchUXIntelligenceEngine()

    telemetry = [
        UXInteractionTelemetry(
            route="/checkout",
            component_target="PaymentForm",
            avg_interaction_latency_ms=120.0,
            abandonment_rate=0.35,  # High friction
            error_count=2,
            cls_score=0.01,
        ),
        UXInteractionTelemetry(
            route="/dashboard",
            component_target="TelemetryFeed",
            avg_interaction_latency_ms=45.0,
            abandonment_rate=0.05,
            error_count=0,
            cls_score=0.12,  # Layout shift
        ),
    ]

    proposals = engine.evaluate_telemetry(telemetry)
    assert len(proposals) == 2

    prop_friction = proposals[0]
    assert prop_friction.category == UXIssueCategory.USABILITY_FRICTION
    assert "Progressive Disclosure" in prop_friction.recommended_design_change

    prop_cls = proposals[1]
    assert prop_cls.category == UXIssueCategory.PERFORMANCE_SLOWDOWN
    assert "Skeleton" in prop_cls.recommended_design_change


def test_specialist_agents_registry_expanded():
    """Verify 21 UI/UX specialist agent roles."""
    assert len(CANONICAL_UIUX_AGENTS) == 21
    assert "@agent:uiux-principal-architect" in CANONICAL_UIUX_AGENTS
    assert "@agent:ai-ux-architect" in CANONICAL_UIUX_AGENTS
    assert "@agent:ux-optimization-specialist" in CANONICAL_UIUX_AGENTS


def test_16_design_lifecycle_phases_and_orchestrator():
    """Verify 16 phases and DesignLifecycleOrchestrator."""
    assert len(CANONICAL_DESIGN_PHASES) == 16

    with tempfile.TemporaryDirectory() as temp_dir:
        temp_root = Path(temp_dir)
        orchestrator = DesignLifecycleOrchestrator(workspace_root=temp_root)

        res_a = orchestrator.execute_lifecycle(
            project_name="AI Agent Platform",
            project_description="Multi-agent swarm coordination terminal.",
            mode=DesignOperatingMode.MODE_A_NEW_PRODUCT,
            archetype=ApplicationArchetype.AI,
            target_docs_dir="docs",
        )
        assert res_a.success is True
        assert res_a.total_phases == 16
        assert len(res_a.generated_deliverables) == 16
        assert (temp_root / "docs" / "PRODUCT_DESIGN_BRIEF.md").is_file()
        assert (temp_root / "docs" / "DESIGN_HANDOFF_PACKAGE.md").is_file()


def test_anti_patterns_registry_and_gate():
    """Verify 28 anti-patterns and Quality Gate checkpoints."""
    assert len(CANONICAL_ANTI_PATTERNS) == 28
    assert len(CANONICAL_DESIGN_PATTERNS) == 14

    gate = DesignQualityGate()
    clean_spec = """
    # Clean Specification
    --surface-0: #050506;
    --text-primary: #FAFAFA;
    WCAG 2.2 Contrast: 15.2:1 against canvas.
    Tabular Numerics: font-variant-numeric: tabular-nums;
    """
    res = gate.evaluate_checkpoint(
        QualityCheckpointId.CHECKPOINT_B_SYSTEM,
        clean_spec,
        "docs/DESIGN_SYSTEM.md"
    )
    assert res.passed is True
