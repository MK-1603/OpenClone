"""Centralized UI/UX Engineering Intelligence System Registry.

Integrates the 20 UI/UX Domains, Token Engines, Component Specifications,
Specialized Agent Roles, and Standardized Workflows into a unified subsystem.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from openclone.uiux.domains import CANONICAL_UIUX_DOMAINS, UIUXDomainDefinition, UIUXDomainId
from openclone.uiux.tokens import (
    BUTTON_DIMENSIONS,
    CANONICAL_SPACING_SCALE,
    CANONICAL_TYPOGRAPHY_SCALE,
    ColorEngine,
    ColorToken,
    CONTAINER_MAX_WIDTHS,
    ELEVATION_SHADOWS,
    INPUT_DIMENSIONS,
    InteractionState,
    TypographyToken,
)
from openclone.uiux.components import CANONICAL_COMPONENT_CATALOG, ComponentSpec
from openclone.uiux.workflows import CANONICAL_UIUX_WORKFLOWS, UIUXWorkflow, UIUXWorkflowType
from openclone.uiux.quality import UIUXQualityAuditor, QualityScorecard


@dataclass
class UIUXSpecialistAgent:
    """Specialized UI/UX Agent Role definition."""
    agent_id: str
    name: str
    title: str
    lead_domain: UIUXDomainId
    description: str
    primary_skills: List[str]
    input_artifacts: List[str]
    output_artifacts: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "agent_id": self.agent_id,
            "name": self.name,
            "title": self.title,
            "lead_domain": self.lead_domain.value,
            "description": self.description,
            "skills": self.primary_skills,
            "inputs": self.input_artifacts,
            "outputs": self.output_artifacts,
        }


CANONICAL_UIUX_AGENTS: Dict[str, UIUXSpecialistAgent] = {
    "@agent:uiux-principal-architect": UIUXSpecialistAgent(
        agent_id="@agent:uiux-principal-architect",
        name="UI/UX Principal Architect",
        title="Department Lead",
        lead_domain=UIUXDomainId.D01_DESIGN_STRATEGY,
        description="Leads the UI/UX Engineering Department, orchestrating end-to-end design strategy, brand aesthetics, and cross-domain reviews.",
        primary_skills=["design-taste-frontend", "ux-pro"],
        input_artifacts=["docs/PRD.md"],
        output_artifacts=["Design Strategy Brief", "docs/DESIGN.md"],
    ),
    "@agent:ux-researcher": UIUXSpecialistAgent(
        agent_id="@agent:ux-researcher",
        name="UX Research Agent",
        title="Research Specialist",
        lead_domain=UIUXDomainId.D02_UX_RESEARCH,
        description="Frames user problems, defines user personas, maps real-world environmental constraints, and formulates Jobs-To-Be-Done.",
        primary_skills=["ux-pro"],
        input_artifacts=["docs/PRD.md"],
        output_artifacts=["User Personas", "JTBD Matrix"],
    ),
    "@agent:information-architect": UIUXSpecialistAgent(
        agent_id="@agent:information-architect",
        name="Information Architect",
        title="IA Specialist",
        lead_domain=UIUXDomainId.D03_INFORMATION_ARCHITECTURE,
        description="Structures global navigation hierarchies, site taxonomy, mental models, and content classification.",
        primary_skills=["ux-pro"],
        input_artifacts=["User Personas", "JTBD Matrix"],
        output_artifacts=["Site Map", "Navigation Hierarchy"],
    ),
    "@agent:user-flow-designer": UIUXSpecialistAgent(
        agent_id="@agent:user-flow-designer",
        name="User Flow Designer",
        title="Task Flow Specialist",
        lead_domain=UIUXDomainId.D05_USER_FLOW_ENGINEERING,
        description="Maps end-to-end decision trees, form friction minimization, and guaranteed recovery paths for all edge cases.",
        primary_skills=["ux-pro"],
        input_artifacts=["Navigation Hierarchy"],
        output_artifacts=["User Flow Diagrams"],
    ),
    "@agent:wireframe-architect": UIUXSpecialistAgent(
        agent_id="@agent:wireframe-architect",
        name="Wireframe Architect",
        title="Structural Layout Specialist",
        lead_domain=UIUXDomainId.D06_WIREFRAME_ENGINEERING,
        description="Builds low-fidelity structural blueprints and responsive zoning at 1440, 1024, and 390 viewports.",
        primary_skills=["ux-pro"],
        input_artifacts=["User Flow Diagrams"],
        output_artifacts=["Structural Wireframes"],
    ),
    "@agent:ui-designer": UIUXSpecialistAgent(
        agent_id="@agent:ui-designer",
        name="UI Designer",
        title="Visual Interface Specialist",
        lead_domain=UIUXDomainId.D07_VISUAL_INTERFACE_DESIGN,
        description="Crafts obsidian surfaces, top specular highlights, authentic typography, and genuine vector icons.",
        primary_skills=["design-taste-frontend", "design-system-engineering"],
        input_artifacts=["Structural Wireframes"],
        output_artifacts=["High-Fidelity UI Specs"],
    ),
    "@agent:typography-specialist": UIUXSpecialistAgent(
        agent_id="@agent:typography-specialist",
        name="Typography Specialist",
        title="Type & Hierarchy Specialist",
        lead_domain=UIUXDomainId.D12_TYPOGRAPHY_ENGINEERING,
        description="Manages modular type scales, negative tracking, line heights, and tabular numeric telemetry.",
        primary_skills=["typography-standards"],
        input_artifacts=["docs/DESIGN.md"],
        output_artifacts=["Typography Token Scale"],
    ),
    "@agent:color-system-specialist": UIUXSpecialistAgent(
        agent_id="@agent:color-system-specialist",
        name="Color System Specialist",
        title="Palette & Contrast Specialist",
        lead_domain=UIUXDomainId.D13_COLOR_ENGINEERING,
        description="Calculates WCAG relative luminance, 50-950 scale steps, and multi-format (HEX, RGB, HSL, OKLCH) color palettes.",
        primary_skills=["design-system-engineering"],
        input_artifacts=["docs/DESIGN.md"],
        output_artifacts=["Color Token Palette"],
    ),
    "@agent:design-system-engineer": UIUXSpecialistAgent(
        agent_id="@agent:design-system-engineer",
        name="Design System Engineer",
        title="Token & Theme Specialist",
        lead_domain=UIUXDomainId.D08_DESIGN_SYSTEM_ENGINEERING,
        description="Maintains 3-tier token hierarchy, dark/light theme switching, and compiles CSS variables and Tailwind themes.",
        primary_skills=["design-system-engineering"],
        input_artifacts=["Color Token Palette", "Typography Token Scale"],
        output_artifacts=["Design Tokens Registry"],
    ),
    "@agent:component-architect": UIUXSpecialistAgent(
        agent_id="@agent:component-architect",
        name="Component Architect",
        title="Component Contract Specialist",
        lead_domain=UIUXDomainId.D09_COMPONENT_ARCHITECTURE,
        description="Defines reusable component specifications, dimensional bounds, variants, and 6-state operational matrices.",
        primary_skills=["design-system-engineering", "frontend-engineering"],
        input_artifacts=["Design Tokens Registry"],
        output_artifacts=["Component Specification Library"],
    ),
    "@agent:responsive-design-engineer": UIUXSpecialistAgent(
        agent_id="@agent:responsive-design-engineer",
        name="Responsive Design Engineer",
        title="Multi-Device Layout Specialist",
        lead_domain=UIUXDomainId.D11_RESPONSIVE_ENGINEERING,
        description="Ensures seamless adaptation across mobile, tablet, and desktop with 48px touch target compliance.",
        primary_skills=["responsive-engineering"],
        input_artifacts=["Component Specification Library"],
        output_artifacts=["Responsive Breakpoint Matrix"],
    ),
    "@agent:interaction-designer": UIUXSpecialistAgent(
        agent_id="@agent:interaction-designer",
        name="Interaction Designer",
        title="Micro-Interaction Specialist",
        lead_domain=UIUXDomainId.D10_INTERACTION_DESIGN,
        description="Designs tactile button depression (1px active press), card lifts, and immediate interaction feedback.",
        primary_skills=["motion-design", "design-taste-frontend"],
        input_artifacts=["Component Specification Library"],
        output_artifacts=["Tactile Interaction Rules"],
    ),
    "@agent:motion-designer": UIUXSpecialistAgent(
        agent_id="@agent:motion-designer",
        name="Motion Designer",
        title="Spring Physics Specialist",
        lead_domain=UIUXDomainId.D16_MOTION_ANIMATION_ENGINEERING,
        description="Implements 60fps compositor-only springs, hero choreography, and prefers-reduced-motion accessibility fallbacks.",
        primary_skills=["motion-design"],
        input_artifacts=["Tactile Interaction Rules"],
        output_artifacts=["Spring Animation Library"],
    ),
    "@agent:accessibility-auditor": UIUXSpecialistAgent(
        agent_id="@agent:accessibility-auditor",
        name="Accessibility Auditor",
        title="WCAG 2.2 Specialist",
        lead_domain=UIUXDomainId.D15_ACCESSIBILITY_ENGINEERING,
        description="Verifies WCAG 2.2 AA/AAA contrast ratios (>= 4.5:1), keyboard tab-walk traps, and semantic ARIA tree.",
        primary_skills=["accessibility-engineering"],
        input_artifacts=["Component Specification Library", "Color Token Palette"],
        output_artifacts=["WCAG Compliance Audit"],
    ),
    "@agent:design-to-code-engineer": UIUXSpecialistAgent(
        agent_id="@agent:design-to-code-engineer",
        name="Design-to-Code Engineer",
        title="Implementation Specialist",
        lead_domain=UIUXDomainId.D17_DESIGN_TO_CODE_ENGINEERING,
        description="Translates design specifications and token mappings into production React, Vue, Svelte, or HTML/CSS code.",
        primary_skills=["frontend-engineering", "design-taste-frontend"],
        input_artifacts=["Component Specification Library", "Design Tokens Registry"],
        output_artifacts=["Production UI Components"],
    ),
    "@agent:visual-qa-engineer": UIUXSpecialistAgent(
        agent_id="@agent:visual-qa-engineer",
        name="Visual QA Engineer",
        title="Quality Assurance Specialist",
        lead_domain=UIUXDomainId.D18_VISUAL_QUALITY_ASSURANCE,
        description="Performs automated headless CDP browser testing, visual regression audits, and anti-AI-slop rule checks.",
        primary_skills=["testing-verification", "design-taste-frontend"],
        input_artifacts=["Production UI Components"],
        output_artifacts=["Visual QA Scorecard"],
    ),
    "@agent:ux-optimization-specialist": UIUXSpecialistAgent(
        agent_id="@agent:ux-optimization-specialist",
        name="UX Optimization Specialist",
        title="Performance & Usability Specialist",
        lead_domain=UIUXDomainId.D20_DESIGN_OPTIMIZATION,
        description="Audits and optimizes Core Web Vitals (CLS < 0.05, INP < 150ms), CSS bundle weights, and frame budgets.",
        primary_skills=["performance-engineering"],
        input_artifacts=["Production UI Components", "Visual QA Scorecard"],
        output_artifacts=["Performance Optimization Report"],
    ),
}


class UIUXEngineeringRegistry:
    """Central registry and query engine for OpenClone UI/UX Engineering Intelligence."""

    def __init__(self):
        self.domains = CANONICAL_UIUX_DOMAINS
        self.agents = CANONICAL_UIUX_AGENTS
        self.components = CANONICAL_COMPONENT_CATALOG
        self.workflows = CANONICAL_UIUX_WORKFLOWS
        self.auditor = UIUXQualityAuditor()

    def get_domain(self, domain_id: UIUXDomainId | str) -> Optional[UIUXDomainDefinition]:
        if isinstance(domain_id, str):
            try:
                domain_id = UIUXDomainId(domain_id)
            except ValueError:
                return None
        return self.domains.get(domain_id)

    def list_domains(self) -> List[Dict[str, Any]]:
        return [d.to_dict() for d in self.domains.values()]

    def get_agent(self, agent_id: str) -> Optional[UIUXSpecialistAgent]:
        return self.agents.get(agent_id)

    def list_agents(self) -> List[Dict[str, Any]]:
        return [a.to_dict() for a in self.agents.values()]

    def get_component(self, name: str) -> Optional[ComponentSpec]:
        return self.components.get(name)

    def list_components(self) -> List[Dict[str, Any]]:
        return [c.to_dict() for c in self.components.values()]

    def get_workflow(self, workflow_id: UIUXWorkflowType | str) -> Optional[UIUXWorkflow]:
        if isinstance(workflow_id, str):
            try:
                workflow_id = UIUXWorkflowType(workflow_id)
            except ValueError:
                return None
        return self.workflows.get(workflow_id)

    def list_workflows(self) -> List[Dict[str, Any]]:
        return [w.to_dict() for w in self.workflows.values()]

    def audit_css(self, css_text: str, source_path: str = "inline") -> QualityScorecard:
        return self.auditor.audit_css_content(css_text, source_path)


# Global singleton instance
uiux_registry = UIUXEngineeringRegistry()
