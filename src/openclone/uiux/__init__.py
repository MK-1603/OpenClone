"""OpenClone UI/UX Engineering Intelligence System.

Centralized subsystem providing professional-grade visual, structural, and lifecycle engineering:
- 16 Design Phases across 6 Stages
- Design Lifecycle Orchestrator with 3 Operating Modes (A: New Product, B: Redesign, C: Design-to-Code)
- 20 UI/UX Engineering Domains
- Granular Color, Typography, Spacing, Dimension, and Elevation Tokens
- Reusable Component Specifications with 6-State Operational Matrices
- 17 Specialized UI/UX Engineering Agent Roles
- Standardized Workflows & Quality Evaluation Gating
"""

from openclone.uiux.phases import (
    CANONICAL_DESIGN_PHASES,
    DesignPhaseDefinition,
    DesignPhaseId,
    DesignStageId,
    PhaseExecutionStatus,
)
from openclone.uiux.generator import (
    DesignDeliverableContext,
    DesignDeliverablesGenerator,
)
from openclone.uiux.orchestrator import (
    DesignLifecycleOrchestrator,
    DesignOperatingMode,
    LifecycleOrchestrationResult,
    PhaseExecutionRecord,
)
from openclone.uiux.domains import (
    CANONICAL_UIUX_DOMAINS,
    UIUXDomainDefinition,
    UIUXDomainId,
)
from openclone.uiux.tokens import (
    BUTTON_DIMENSIONS,
    CANONICAL_SPACING_SCALE,
    CANONICAL_TYPOGRAPHY_SCALE,
    ColorEngine,
    ColorScaleStep,
    ColorToken,
    CONTAINER_MAX_WIDTHS,
    ELEVATION_SHADOWS,
    INPUT_DIMENSIONS,
    InteractionState,
    OKLCHColor,
    SPECULAR_TOP_LIGHT,
    TypographyToken,
)
from openclone.uiux.components import (
    CANONICAL_COMPONENT_CATALOG,
    ComponentCategory,
    ComponentSpec,
)
from openclone.uiux.workflows import (
    CANONICAL_UIUX_WORKFLOWS,
    UIUXWorkflow,
    UIUXWorkflowType,
    WorkflowStep,
)
from openclone.uiux.quality import (
    QualityFinding,
    QualityScorecard,
    QualitySeverity,
    UIUXQualityAuditor,
)
from openclone.uiux.registry import (
    CANONICAL_UIUX_AGENTS,
    UIUXEngineeringRegistry,
    UIUXSpecialistAgent,
    uiux_registry,
)

__all__ = [
    # Lifecycle Phases & Stages
    "CANONICAL_DESIGN_PHASES",
    "DesignPhaseDefinition",
    "DesignPhaseId",
    "DesignStageId",
    "PhaseExecutionStatus",
    "DesignDeliverableContext",
    "DesignDeliverablesGenerator",
    "DesignLifecycleOrchestrator",
    "DesignOperatingMode",
    "LifecycleOrchestrationResult",
    "PhaseExecutionRecord",
    # Domains & Architecture
    "CANONICAL_UIUX_DOMAINS",
    "UIUXDomainDefinition",
    "UIUXDomainId",
    "ColorEngine",
    "ColorScaleStep",
    "ColorToken",
    "OKLCHColor",
    "TypographyToken",
    "CANONICAL_TYPOGRAPHY_SCALE",
    "CANONICAL_SPACING_SCALE",
    "BUTTON_DIMENSIONS",
    "INPUT_DIMENSIONS",
    "CONTAINER_MAX_WIDTHS",
    "ELEVATION_SHADOWS",
    "SPECULAR_TOP_LIGHT",
    "InteractionState",
    "ComponentCategory",
    "ComponentSpec",
    "CANONICAL_COMPONENT_CATALOG",
    "UIUXWorkflowType",
    "WorkflowStep",
    "UIUXWorkflow",
    "CANONICAL_UIUX_WORKFLOWS",
    "QualitySeverity",
    "QualityFinding",
    "QualityScorecard",
    "UIUXQualityAuditor",
    "UIUXSpecialistAgent",
    "CANONICAL_UIUX_AGENTS",
    "UIUXEngineeringRegistry",
    "uiux_registry",
]
