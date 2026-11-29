"""The 20 UI/UX Engineering Domains of OpenClone.

Defines the centralized UI/UX Engineering Department covering the complete design lifecycle:
From Design Strategy and UX Research to Granular Component Architecture, Accessibility,
and Design Optimization.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class UIUXDomainId(str, Enum):
    D01_DESIGN_STRATEGY = "01-design-strategy"
    D02_UX_RESEARCH = "02-ux-research"
    D03_INFORMATION_ARCHITECTURE = "03-information-architecture"
    D04_USER_EXPERIENCE_ARCHITECTURE = "04-user-experience-architecture"
    D05_USER_FLOW_ENGINEERING = "05-user-flow-engineering"
    D06_WIREFRAME_ENGINEERING = "06-wireframe-engineering"
    D07_VISUAL_INTERFACE_DESIGN = "07-visual-interface-design"
    D08_DESIGN_SYSTEM_ENGINEERING = "08-design-system-engineering"
    D09_COMPONENT_ARCHITECTURE = "09-component-architecture"
    D10_INTERACTION_DESIGN = "10-interaction-design"
    D11_RESPONSIVE_ENGINEERING = "11-responsive-engineering"
    D12_TYPOGRAPHY_ENGINEERING = "12-typography-engineering"
    D13_COLOR_ENGINEERING = "13-color-engineering"
    D14_LAYOUT_ENGINEERING = "14-layout-engineering"
    D15_ACCESSIBILITY_ENGINEERING = "15-accessibility-engineering"
    D16_MOTION_ANIMATION_ENGINEERING = "16-motion-animation-engineering"
    D17_DESIGN_TO_CODE_ENGINEERING = "17-design-to-code-engineering"
    D18_VISUAL_QUALITY_ASSURANCE = "18-visual-quality-assurance"
    D19_USABILITY_TESTING = "19-usability-testing"
    D20_DESIGN_OPTIMIZATION = "20-design-optimization"


@dataclass
class UIUXDomainDefinition:
    """Canonical specification for one of the 20 UI/UX Engineering Domains."""
    domain_id: UIUXDomainId
    title: str
    lead_role: str
    description: str
    responsibilities: List[str]
    inputs: List[str]
    outputs: List[str]
    skills: List[str]
    dependencies: List[UIUXDomainId] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "domain_id": self.domain_id.value,
            "title": self.title,
            "lead_role": self.lead_role,
            "description": self.description,
            "responsibilities": self.responsibilities,
            "inputs": self.inputs,
            "outputs": self.outputs,
            "skills": self.skills,
            "dependencies": [d.value for d in self.dependencies],
        }


CANONICAL_UIUX_DOMAINS: Dict[UIUXDomainId, UIUXDomainDefinition] = {
    UIUXDomainId.D01_DESIGN_STRATEGY: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D01_DESIGN_STRATEGY,
        title="Design Strategy",
        lead_role="Principal UI/UX Architect",
        description="Aligns product market goals, brand aesthetics, competitive landscape, and UX vision into clear engineering principles.",
        responsibilities=[
            "Establish product archetype (SaaS, Mobile, Developer Tool, AI Swarm).",
            "Define visual aesthetic direction (Obsidian Luxury, Swiss Minimalist, Technical Utility).",
            "Set measurable UX metrics (Task Completion Time, Error Rates, Cognitive Load).",
        ],
        inputs=["Business Requirements", "Market Context", "Product Archetype"],
        outputs=["Design Strategy Brief", "UX Vision Document"],
        skills=["design-taste-frontend", "ux-pro"],
        dependencies=[],
    ),
    UIUXDomainId.D02_UX_RESEARCH: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D02_UX_RESEARCH,
        title="UX Research",
        lead_role="UX Researcher",
        description="Conducts discovery, user problem framing, behavioral modeling, Jobs-To-Be-Done (JTBD), and persona definitions.",
        responsibilities=[
            "Formulate Jobs-To-Be-Done and real-world user constraints.",
            "Map user pain points and workflow bottlenecks.",
            "Validate mental models for technical and operational users.",
        ],
        inputs=["Design Strategy Brief", "User Interviews", "Analytics Data"],
        outputs=["User Personas", "JTBD Matrix", "Research Insights Report"],
        skills=["ux-pro"],
        dependencies=[UIUXDomainId.D01_DESIGN_STRATEGY],
    ),
    UIUXDomainId.D03_INFORMATION_ARCHITECTURE: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D03_INFORMATION_ARCHITECTURE,
        title="Information Architecture",
        lead_role="Information Architect",
        description="Structures global navigation hierarchies, taxonomy, mental models, and content classification.",
        responsibilities=[
            "Design site maps, navigation drawer trees, and breadcrumb structures.",
            "Classify content into primary, secondary, and contextual tiers.",
            "Eliminate dead ends and deep nesting.",
        ],
        inputs=["Research Insights Report", "Product Features List"],
        outputs=["Site Map", "Navigation Hierarchy", "Taxonomy Specification"],
        skills=["ux-pro"],
        dependencies=[UIUXDomainId.D02_UX_RESEARCH],
    ),
    UIUXDomainId.D04_USER_EXPERIENCE_ARCHITECTURE: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D04_USER_EXPERIENCE_ARCHITECTURE,
        title="User Experience Architecture",
        lead_role="UX Architect",
        description="Governs page-level floorplans, spatial section pacing, container models, and cognitive focus.",
        responsibilities=[
            "Enforce one primary hero per screen height (1440x900).",
            "Establish progressive disclosure patterns for complex data.",
            "Define application workspace layout schemas (Master-Detail, Full-Bleed Canvas, Single-Pane Deck).",
        ],
        inputs=["Navigation Hierarchy", "Taxonomy Specification"],
        outputs=["Workspace Layout Schemas", "Page Floorplan Manifest"],
        skills=["ux-pro", "design-taste-frontend"],
        dependencies=[UIUXDomainId.D03_INFORMATION_ARCHITECTURE],
    ),
    UIUXDomainId.D05_USER_FLOW_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D05_USER_FLOW_ENGINEERING,
        title="User Flow Engineering",
        lead_role="User Flow Designer",
        description="Maps step-by-step task completion pathways, decision points, validation gates, and error recovery routes.",
        responsibilities=[
            "Construct end-to-end user journey diagrams with branching logic.",
            "Ensure recovery paths for every potential error or network failure.",
            "Minimize click count and form friction on critical conversion tasks.",
        ],
        inputs=["Page Floorplan Manifest", "JTBD Matrix"],
        outputs=["User Flow Diagrams", "Decision & Validation Trees"],
        skills=["ux-pro"],
        dependencies=[UIUXDomainId.D04_USER_EXPERIENCE_ARCHITECTURE],
    ),
    UIUXDomainId.D06_WIREFRAME_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D06_WIREFRAME_ENGINEERING,
        title="Wireframe Engineering",
        lead_role="Wireframe Architect",
        description="Creates structural blueprints, component zoning, and responsive layout wireframes without visual styling distraction.",
        responsibilities=[
            "Define layout zoning for desktop (1440px), tablet (1024px), and mobile (390px).",
            "Position essential inputs, primary CTA anchors, and telemetry feeds.",
            "Verify information hierarchy before styling begins.",
        ],
        inputs=["User Flow Diagrams", "Workspace Layout Schemas"],
        outputs=["Structural Wireframes", "Layout Zoning Blueprints"],
        skills=["ux-pro"],
        dependencies=[UIUXDomainId.D05_USER_FLOW_ENGINEERING],
    ),
    UIUXDomainId.D07_VISUAL_INTERFACE_DESIGN: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D07_VISUAL_INTERFACE_DESIGN,
        title="Visual Interface Design",
        lead_role="UI Designer",
        description="Crafts high-fidelity visual representations, surfaces, borders, iconography, and luxury aesthetic details.",
        responsibilities=[
            "Implement obsidian surface elevation hierarchy with top specular edge lights.",
            "Design authentic data displays, cards, badges, and controls.",
            "Eliminate AI tropes (purple gradient slop, unmotivated blur blobs).",
        ],
        inputs=["Structural Wireframes", "Design Strategy Brief"],
        outputs=["High-Fidelity UI Specs", "Visual Theme Profiles"],
        skills=["design-taste-frontend", "design-system-engineering"],
        dependencies=[UIUXDomainId.D06_WIREFRAME_ENGINEERING],
    ),
    UIUXDomainId.D08_DESIGN_SYSTEM_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D08_DESIGN_SYSTEM_ENGINEERING,
        title="Design System Engineering",
        lead_role="Design Systems Engineer",
        description="Architects the 3-tier token hierarchy (Primitive -> Semantic -> Component), theme switching, and CSS variables.",
        responsibilities=[
            "Maintain centralized token registry with versioning and circular reference checks.",
            "Provide light, dark, and system theme mode persistence.",
            "Compile design tokens into CSS variables, Tailwind configs, and JSON artifacts.",
        ],
        inputs=["High-Fidelity UI Specs", "Visual Theme Profiles"],
        outputs=["Design Tokens Registry", "CSS Theme Custom Properties", "Tailwind Theme Extension"],
        skills=["design-system-engineering"],
        dependencies=[UIUXDomainId.D07_VISUAL_INTERFACE_DESIGN],
    ),
    UIUXDomainId.D09_COMPONENT_ARCHITECTURE: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D09_COMPONENT_ARCHITECTURE,
        title="Component Architecture",
        lead_role="Component Architect",
        description="Specifies granular component contracts, variants, dimensional bounding boxes, and slots.",
        responsibilities=[
            "Specify button, input, card, modal, and data table variants.",
            "Define explicit dimensions (sm: 28px, md: 36px, lg: 44px, xl: 52px).",
            "Enforce strict prop contracts and composability.",
        ],
        inputs=["Design Tokens Registry"],
        outputs=["Component Specification Library", "Component Props Contract"],
        skills=["design-system-engineering", "frontend-engineering"],
        dependencies=[UIUXDomainId.D08_DESIGN_SYSTEM_ENGINEERING],
    ),
    UIUXDomainId.D10_INTERACTION_DESIGN: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D10_INTERACTION_DESIGN,
        title="Interaction Design",
        lead_role="Interaction Designer",
        description="Engineers discrete interaction states (Hover, Active, Focus, Pressed, Disabled) and tactile feedback.",
        responsibilities=[
            "Implement 1px button depression and scale 0.985 on `:active`.",
            "Provide 2px lift and soft shadow expansion on linked cards.",
            "Ensure keyboard focus-visible rings with 2px offset.",
        ],
        inputs=["Component Specification Library"],
        outputs=["6-State Component Matrix", "Tactile Interaction Rules"],
        skills=["motion-design", "design-taste-frontend"],
        dependencies=[UIUXDomainId.D09_COMPONENT_ARCHITECTURE],
    ),
    UIUXDomainId.D11_RESPONSIVE_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D11_RESPONSIVE_ENGINEERING,
        title="Responsive Engineering",
        lead_role="Responsive Design Engineer",
        description="Governs multi-viewport adaptations, fluid layouts, touch targets, and mobile-first ergonomics.",
        responsibilities=[
            "Enforce 48px minimum touch targets on mobile viewports.",
            "Adapt layouts seamlessly across 320px, 390px, 768px, 1024px, 1440px, and ultrawide.",
            "Eliminate horizontal scroll overflows.",
        ],
        inputs=["Component Specification Library", "Layout Zoning Blueprints"],
        outputs=["Responsive Breakpoint Matrix", "Touch Target Audit Report"],
        skills=["responsive-engineering"],
        dependencies=[UIUXDomainId.D09_COMPONENT_ARCHITECTURE],
    ),
    UIUXDomainId.D12_TYPOGRAPHY_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D12_TYPOGRAPHY_ENGINEERING,
        title="Typography Engineering",
        lead_role="Typography Specialist",
        description="Manages modular type scales, line-height ratios, negative tracking, and tabular numeric telemetry.",
        responsibilities=[
            "Implement Major Third modular scale with tight negative header tracking.",
            "Enforce `tabular-nums` for all real-time metrics, counters, and prices.",
            "Configure variable font loading and robust fallback font stacks.",
        ],
        inputs=["Design Tokens Registry"],
        outputs=["Typography Token Scale", "Font Face Configuration"],
        skills=["typography-standards", "design-system-engineering"],
        dependencies=[UIUXDomainId.D08_DESIGN_SYSTEM_ENGINEERING],
    ),
    UIUXDomainId.D13_COLOR_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D13_COLOR_ENGINEERING,
        title="Color Engineering",
        lead_role="Color System Specialist",
        description="Generates mathematically balanced color palettes across HEX, RGB, HSL, and OKLCH with WCAG contrast verification.",
        responsibilities=[
            "Calculate exact WCAG 2.1 relative luminance and contrast ratios.",
            "Generate 50-950 color steps with perceptual lightness grading.",
            "Map semantic roles (Success, Warning, Error, Info, Surface, Text).",
        ],
        inputs=["Visual Theme Profiles"],
        outputs=["Full Color Token Palette", "Contrast Verification Matrix"],
        skills=["design-system-engineering"],
        dependencies=[UIUXDomainId.D08_DESIGN_SYSTEM_ENGINEERING],
    ),
    UIUXDomainId.D14_LAYOUT_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D14_LAYOUT_ENGINEERING,
        title="Layout Engineering",
        lead_role="Layout Engineer",
        description="Executes Flexbox, CSS Grid, container queries, and the 22-step spacing scale.",
        responsibilities=[
            "Implement CSS Grid systems with consistent gap tokens.",
            "Enforce maximum content boundaries (compact: 448px, standard: 896px, dashboard: 1280px).",
            "Govern Z-index stacking context tiers (0-1000).",
        ],
        inputs=["Workspace Layout Schemas", "Design Tokens Registry"],
        outputs=["Layout Grid Templates", "Spacing Constraint Matrix"],
        skills=["responsive-engineering", "frontend-engineering"],
        dependencies=[UIUXDomainId.D08_DESIGN_SYSTEM_ENGINEERING],
    ),
    UIUXDomainId.D15_ACCESSIBILITY_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D15_ACCESSIBILITY_ENGINEERING,
        title="Accessibility Engineering",
        lead_role="Accessibility Auditor",
        description="Validates WCAG 2.2 AA/AAA compliance, screen reader tree, ARIA attributes, and keyboard traps.",
        responsibilities=[
            "Verify minimum 4.5:1 text contrast (7:1 for high-contrast obsidian).",
            "Ensure full keyboard navigation with visible focus indicators.",
            "Validate semantic landmarks and ARIA live regions for streaming content.",
        ],
        inputs=["High-Fidelity UI Specs", "Full Color Token Palette"],
        outputs=["WCAG Compliance Audit", "Accessibility Remediation Plan"],
        skills=["accessibility-engineering"],
        dependencies=[UIUXDomainId.D13_COLOR_ENGINEERING],
    ),
    UIUXDomainId.D16_MOTION_ANIMATION_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D16_MOTION_ANIMATION_ENGINEERING,
        title="Motion and Animation Engineering",
        lead_role="Motion Designer",
        description="Implements 60fps compositor physics springs, entrance choreography, and `prefers-reduced-motion`.",
        responsibilities=[
            "Animate strictly `transform` and `opacity` to avoid reflows.",
            "Implement snappy (400/30) and smooth (260/24) harmonic springs.",
            "Enforce zero-motion instant cut fallbacks for reduced-motion users.",
        ],
        inputs=["Component Specification Library", "Tactile Interaction Rules"],
        outputs=["Motion Tokens Configuration", "Spring Animation Library"],
        skills=["motion-design"],
        dependencies=[UIUXDomainId.D10_INTERACTION_DESIGN],
    ),
    UIUXDomainId.D17_DESIGN_TO_CODE_ENGINEERING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D17_DESIGN_TO_CODE_ENGINEERING,
        title="Design-to-Code Engineering",
        lead_role="Design-to-Code Engineer",
        description="Translates design specs, token mappings, and component blueprints into production React, Vue, Svelte, or HTML/CSS.",
        responsibilities=[
            "Generate type-safe component code with clean prop interfaces.",
            "Bind CSS theme variables to JSX/HTML without hardcoded hex values.",
            "Include proper ARIA attributes and 6-state styling.",
        ],
        inputs=["Component Specification Library", "Design Tokens Registry", "Motion Tokens Configuration"],
        outputs=["Production UI Components", "Component Unit Tests"],
        skills=["frontend-engineering", "design-taste-frontend"],
        dependencies=[UIUXDomainId.D09_COMPONENT_ARCHITECTURE, UIUXDomainId.D16_MOTION_ANIMATION_ENGINEERING],
    ),
    UIUXDomainId.D18_VISUAL_QUALITY_ASSURANCE: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D18_VISUAL_QUALITY_ASSURANCE,
        title="Visual Quality Assurance",
        lead_role="Visual QA Engineer",
        description="Performs headless CDP browser audits, pixel regression checks, and anti-AI-slop rule enforcement.",
        responsibilities=[
            "Capture screenshots across 1440, 1024, 768, and 390 viewports.",
            "Run static anti-slop code scans (`scripts/audit-slop.mjs`).",
            "Verify finish gate compliance (`scripts/gate.mjs -> GATE: PASS`).",
        ],
        inputs=["Production UI Components", "High-Fidelity UI Specs"],
        outputs=["Visual QA Scorecard", "Pixel Difference Report"],
        skills=["testing-verification", "design-taste-frontend"],
        dependencies=[UIUXDomainId.D17_DESIGN_TO_CODE_ENGINEERING],
    ),
    UIUXDomainId.D19_USABILITY_TESTING: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D19_USABILITY_TESTING,
        title="Usability Testing",
        lead_role="Usability Specialist",
        description="Executes cognitive walkthroughs, task completion verification, and friction audits.",
        responsibilities=[
            "Test primary conversion flows against acceptance criteria.",
            "Identify cognitive hesitation points and ambiguous label copy.",
            "Verify error recovery and field validation messaging.",
        ],
        inputs=["Production UI Components", "User Flow Diagrams"],
        outputs=["Usability Friction Report", "Task Success Metrics"],
        skills=["ux-pro"],
        dependencies=[UIUXDomainId.D17_DESIGN_TO_CODE_ENGINEERING],
    ),
    UIUXDomainId.D20_DESIGN_OPTIMIZATION: UIUXDomainDefinition(
        domain_id=UIUXDomainId.D20_DESIGN_OPTIMIZATION,
        title="Design Optimization",
        lead_role="Design Optimization Specialist",
        description="Optimizes Core Web Vitals (CLS < 0.05, INP < 150ms, LCP < 1.5s), CSS bundle size, and render performance.",
        responsibilities=[
            "Eliminate Cumulative Layout Shift by reserving image and container heights.",
            "Purge unused CSS and optimize font subsets.",
            "Audit frame rate budget to guarantee 60 FPS on standard displays.",
        ],
        inputs=["Production UI Components", "Visual QA Scorecard"],
        outputs=["Performance Optimization Report", "Optimized Asset Bundle"],
        skills=["performance-engineering", "frontend-engineering"],
        dependencies=[UIUXDomainId.D18_VISUAL_QUALITY_ASSURANCE],
    ),
}
