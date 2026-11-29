"""Unit tests for OpenClone UI/UX Engineering Intelligence System (UEIS)."""

import pytest
from openclone.uiux import (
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
    # Test hex to rgb
    r, g, b = ColorEngine.hex_to_rgb("#3B82F6")
    assert (r, g, b) == (59, 130, 246)

    # Test rgb to hex
    assert ColorEngine.rgb_to_hex(59, 130, 246) == "#3B82F6"

    # Test rgb to hsl
    h, s, l = ColorEngine.rgb_to_hsl(59, 130, 246)
    assert 215.0 <= h <= 220.0
    assert 85.0 <= s <= 95.0
    assert 55.0 <= l <= 65.0

    # Test OKLCH conversion
    oklch = ColorEngine.rgb_to_oklch(59, 130, 246)
    assert isinstance(oklch, OKLCHColor)
    assert 0.5 <= oklch.lightness <= 0.7
    assert oklch.chroma > 0.1
    assert "oklch(" in oklch.to_css()

    # Test WCAG contrast ratio: White on Black must be 21:1
    contrast = ColorEngine.calculate_contrast("#FFFFFF", "#000000")
    assert contrast == 21.0

    # Test high-contrast dark luxury: #FAFAFA on #050506
    contrast_obsidian = ColorEngine.calculate_contrast("#FAFAFA", "#050506")
    assert contrast_obsidian >= 15.0

    # Test color token creation
    tok = ColorEngine.create_color_token("primary-500", "#3B82F6", "Primary Brand Accent")
    d = tok.to_dict()
    assert d["hex"] == "#3B82F6"
    assert "oklch" in d


def test_typography_and_spacing_scales():
    """Verify typography tokens and 22-step granular spacing scale."""
    assert len(CANONICAL_TYPOGRAPHY_SCALE) == 18
    assert "display-xl" in CANONICAL_TYPOGRAPHY_SCALE
    assert "heading-h1" in CANONICAL_TYPOGRAPHY_SCALE
    assert "body-md" in CANONICAL_TYPOGRAPHY_SCALE
    assert "code-text" in CANONICAL_TYPOGRAPHY_SCALE

    h1_token = CANONICAL_TYPOGRAPHY_SCALE["heading-h1"]
    assert h1_token.font_size_px == 32
    assert h1_token.line_height_px == 40
    assert h1_token.letter_spacing_em == -0.02
    assert "letter-spacing" in h1_token.to_css()

    # Spacing scale must contain 22 distinct steps
    assert len(CANONICAL_SPACING_SCALE) == 22
    for step in [0, 1, 2, 4, 6, 8, 10, 12, 16, 20, 24, 32, 48, 64, 96, 128]:
        assert step in CANONICAL_SPACING_SCALE
        assert CANONICAL_SPACING_SCALE[step] == f"{step}px"


def test_component_specifications_and_dimensions():
    """Verify component catalog, dimensions, and interaction states."""
    assert len(CANONICAL_COMPONENT_CATALOG) >= 12
    assert "Button" in CANONICAL_COMPONENT_CATALOG
    assert "CommandPalette" in CANONICAL_COMPONENT_CATALOG
    assert "StatisticCard" in CANONICAL_COMPONENT_CATALOG

    btn_spec = CANONICAL_COMPONENT_CATALOG["Button"]
    assert len(btn_spec.supported_states) == 7
    assert "sm" in BUTTON_DIMENSIONS
    assert BUTTON_DIMENSIONS["sm"].height == "28px"
    assert BUTTON_DIMENSIONS["md"].height == "36px"
    assert BUTTON_DIMENSIONS["lg"].height == "44px"
    assert BUTTON_DIMENSIONS["xl"].height == "52px"


def test_uiux_workflows_completeness():
    """Verify all 3 standardized workflows are registered with executable steps."""
    assert len(CANONICAL_UIUX_WORKFLOWS) == 3
    for wf_type, wf in CANONICAL_UIUX_WORKFLOWS.items():
        assert wf.workflow_id == wf_type
        assert len(wf.steps) >= 5
        for step in wf.steps:
            assert step.step_number > 0
            assert len(step.name) > 0
            assert len(step.action_description) > 0
            assert len(step.gate_condition) > 0


def test_specialist_agents_registry():
    """Verify 17 UI/UX specialist agent roles."""
    assert len(CANONICAL_UIUX_AGENTS) == 17
    assert "@agent:uiux-principal-architect" in CANONICAL_UIUX_AGENTS
    assert "@agent:typography-specialist" in CANONICAL_UIUX_AGENTS
    assert "@agent:color-system-specialist" in CANONICAL_UIUX_AGENTS
    assert "@agent:accessibility-auditor" in CANONICAL_UIUX_AGENTS
    assert "@agent:motion-designer" in CANONICAL_UIUX_AGENTS

    arch = CANONICAL_UIUX_AGENTS["@agent:uiux-principal-architect"]
    assert arch.lead_domain == UIUXDomainId.D01_DESIGN_STRATEGY


def test_quality_auditor_detections():
    """Verify UIUXQualityAuditor catches AI slop, compositor violations, and spacing errors."""
    auditor = UIUXQualityAuditor()

    # Clean CSS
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
    assert clean_score.overall_score >= 80.0
    assert len(clean_score.findings) == 0

    # Sloppy CSS: excessive blur, layout animation, outline: none, arbitrary spacing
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

    severities = [f.severity for f in sloppy_score.findings]
    assert QualitySeverity.CRITICAL in severities  # outline: none without focus-visible
    assert QualitySeverity.ERROR in severities     # transition: height (compositor violation)
    assert QualitySeverity.WARNING in severities   # blur(80px) and purple gradient
