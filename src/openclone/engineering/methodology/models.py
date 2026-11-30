"""Domain models and contracts for OpenClone 20 Engineering Methodologies."""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional


class MethodologyCategory(str, Enum):
    """The 4 lifecycle categories established in OpenClone EIS."""
    FOUNDATION = "FOUNDATION"
    DEVELOPMENT = "DEVELOPMENT"
    QUALITY = "QUALITY"
    OPERATIONS = "OPERATIONS"


class MethodologyId(str, Enum):
    """The 20 canonical software engineering methodologies."""
    # A. Product & Design Foundation
    PRD_CREATION = "PRD_CREATION"
    DESIGN_SPEC = "DESIGN_SPEC"
    
    # B. Technical Architecture Foundation
    ARCHITECTURE_DESIGN = "ARCHITECTURE_DESIGN"
    DATABASE_DESIGN = "DATABASE_DESIGN"
    API_SPEC = "API_SPEC"
    AGENTS_SPEC = "AGENTS_SPEC"
    
    # C. Project Construction & Development
    IMPLEMENTATION_PLANNING = "IMPLEMENTATION_PLANNING"
    PROJECT_SETUP = "PROJECT_SETUP"
    FEATURE_DEVELOPMENT = "FEATURE_DEVELOPMENT"
    DATABASE_BACKEND_CONNECTION = "DATABASE_BACKEND_CONNECTION"
    AUTH_AUTHORIZATION = "AUTH_AUTHORIZATION"
    
    # D. Integrations & Engineering Quality
    MCP_CONNECTION = "MCP_CONNECTION"
    EXTERNAL_API_INTEGRATION = "EXTERNAL_API_INTEGRATION"
    TESTING_QA = "TESTING_QA"
    DEBUGGING_RCA = "DEBUGGING_RCA"
    SECURITY_AUDIT = "SECURITY_AUDIT"
    CODE_REVIEW_REFACTORING = "CODE_REVIEW_REFACTORING"
    
    # E. Production Operations
    DEPLOYMENT_SETUP = "DEPLOYMENT_SETUP"
    PRODUCTION_MONITORING = "PRODUCTION_MONITORING"
    
    # F. Release Governance
    FINAL_PRODUCTION_AUDIT = "FINAL_PRODUCTION_AUDIT"


@dataclass
class MethodologyContext:
    """Execution context provided to an engineering methodology."""
    project_name: str
    workspace_root: Path
    description: str = ""
    parameters: Dict[str, Any] = field(default_factory=dict)
    active_agent: str = "orchestrator"
    existing_documents: Dict[str, Path] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class MethodologyResult:
    """Standardized result emitted by any engineering methodology execution."""
    methodology_id: MethodologyId
    category: MethodologyCategory
    success: bool
    status: str
    summary: str
    generated_files: List[Path] = field(default_factory=list)
    artifacts: Dict[str, Any] = field(default_factory=dict)
    metrics: Dict[str, Any] = field(default_factory=dict)
    evidence: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    next_recommended_phases: List[MethodologyId] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "methodology_id": self.methodology_id.value,
            "category": self.category.value,
            "success": self.success,
            "status": self.status,
            "summary": self.summary,
            "generated_files": [str(f) for f in self.generated_files],
            "artifacts_keys": list(self.artifacts.keys()),
            "metrics": self.metrics,
            "evidence": self.evidence,
            "errors": self.errors,
            "warnings": self.warnings,
            "next_recommended_phases": [p.value for p in self.next_recommended_phases],
        }


class BaseMethodology(ABC):
    """Abstract Base Class for all 20 OpenClone Engineering Methodologies."""

    @property
    @abstractmethod
    def methodology_id(self) -> MethodologyId:
        """Unique methodology identifier."""
        pass

    @property
    @abstractmethod
    def category(self) -> MethodologyCategory:
        """Lifecycle category."""
        pass

    @property
    @abstractmethod
    def primary_agent(self) -> str:
        """Primary owning specialist agent."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Brief summary of the engineering capability."""
        pass

    @abstractmethod
    def execute(self, context: MethodologyContext) -> MethodologyResult:
        """Execute the methodology logic against the provided project context."""
        pass
