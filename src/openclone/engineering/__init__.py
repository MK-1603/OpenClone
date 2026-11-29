"""
OpenClone Engineering Intelligence System Package.
"""

from openclone.engineering.models import (
    MasterSector,
    KnowledgeType,
    KnowledgeMaturity,
    KnowledgeSourceRef,
    KnowledgeUnit,
)
from openclone.engineering.graph import KnowledgeGraphEngine
from openclone.engineering.capabilities import (
    EngineeringCapability,
    CapabilityRegistry,
)
from openclone.engineering.epse import (
    ProblemCategory,
    SolutionAlternative,
    ProblemSolvingPlan,
    EngineeringProblemSolvingEngine,
)
from openclone.engineering.manager import EngineeringIntelligenceSystem
from src.openclone.engineering.taxonomy import (
    EngineeringDomain,
    EngineeringDomainRegistry,
    DomainDescriptor,
)
from src.openclone.engineering.roles import (
    EngineeringRole,
    EngineeringRoleRegistry,
)
from src.openclone.engineering.skills import (
    EngineeringSkill,
    EngineeringSkillRegistry,
)
from src.openclone.engineering.technologies import (
    TechnologyItem,
    TechnologyCategory,
    TechnologyCatalogRegistry,
)
from src.openclone.engineering.docs import (
    CanonicalDocType,
    DocValidationResult,
    DriftReport,
    DriftSeverity,
    RequirementTrace,
    CanonicalDocumentValidator,
    RequirementTracer,
    DocumentationSynchronizer,
)
from src.openclone.engineering.methodology import (
    MethodologyId,
    MethodologyCategory,
    MethodologyContext,
    MethodologyResult,
    BaseMethodology,
    MethodologyRegistry,
    default_methodology_registry,
)

__all__ = [
    "MasterSector",
    "KnowledgeType",
    "KnowledgeMaturity",
    "KnowledgeSourceRef",
    "KnowledgeUnit",
    "KnowledgeGraphEngine",
    "EngineeringCapability",
    "CapabilityRegistry",
    "ProblemCategory",
    "SolutionAlternative",
    "ProblemSolvingPlan",
    "EngineeringProblemSolvingEngine",
    "EngineeringIntelligenceSystem",
    "EngineeringDomain",
    "EngineeringDomainRegistry",
    "DomainDescriptor",
    "EngineeringRole",
    "EngineeringRoleRegistry",
    "EngineeringSkill",
    "EngineeringSkillRegistry",
    "TechnologyItem",
    "TechnologyCategory",
    "TechnologyCatalogRegistry",
    "CanonicalDocType",
    "DocValidationResult",
    "DriftReport",
    "DriftSeverity",
    "RequirementTrace",
    "CanonicalDocumentValidator",
    "RequirementTracer",
    "DocumentationSynchronizer",
    "MethodologyId",
    "MethodologyCategory",
    "MethodologyContext",
    "MethodologyResult",
    "BaseMethodology",
    "MethodologyRegistry",
    "default_methodology_registry",
]
