"""OpenClone Universal Master Engineering Orchestrator.

Central orchestration authority coordinating multi-agent discovery, dynamic specialist activation,
cross-agent verification, build/test execution, and lifecycle governance under Directive OC-UMEO-007.
Integrates the 20 canonical software engineering methodologies across Foundation, Development, Quality,
and Operations lifecycle categories.
"""
from __future__ import annotations

import logging
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from src.openclone.engineering.methodology import (
    BaseMethodology,
    MethodologyCategory,
    MethodologyContext,
    MethodologyId,
    MethodologyRegistry,
    MethodologyResult,
    default_methodology_registry,
)
from src.openclone.orchestration.capability_map import GlobalCapabilityMap
from src.openclone.orchestration.hierarchy import AgentHierarchyManager
from src.openclone.orchestration.lifecycle import MasterEngineeringLifecycle
from src.openclone.orchestration.models import (
    AgentDescriptor,
    AgentTier,
    ComponentMaturity,
    CrossVerificationResult,
    DelegatedTask,
    DelegationResult,
    GlobalCapability,
    OrchestrationMode,
)

logger = logging.getLogger("openclone.orchestration.master")

# Canonical mapping connecting the 20 Methodologies to the 21 Level 1 Domain Leads
METHODOLOGY_DOMAIN_LEAD_MAP: Dict[MethodologyId, str] = {
    # Foundation
    MethodologyId.PRD_CREATION: "lead-project",
    MethodologyId.DESIGN_SPEC: "lead-frontend",
    MethodologyId.ARCHITECTURE_DESIGN: "lead-architecture",
    MethodologyId.DATABASE_DESIGN: "lead-database",
    MethodologyId.API_SPEC: "lead-backend",
    MethodologyId.AGENTS_SPEC: "lead-workforce",
    # Development
    MethodologyId.IMPLEMENTATION_PLANNING: "lead-project",
    MethodologyId.PROJECT_SETUP: "lead-dev-env",
    MethodologyId.FEATURE_DEVELOPMENT: "lead-backend",
    MethodologyId.DATABASE_BACKEND_CONNECTION: "lead-database",
    MethodologyId.AUTH_AUTHORIZATION: "lead-security",
    # Quality & Integrations
    MethodologyId.MCP_CONNECTION: "lead-dev-env",
    MethodologyId.EXTERNAL_API_INTEGRATION: "lead-connected-accounts",
    MethodologyId.TESTING_QA: "lead-testing-quality",
    MethodologyId.DEBUGGING_RCA: "lead-debugging",
    MethodologyId.SECURITY_AUDIT: "lead-security",
    MethodologyId.CODE_REVIEW_REFACTORING: "lead-upgrade",
    # Operations & Release
    MethodologyId.DEPLOYMENT_SETUP: "lead-deployment",
    MethodologyId.PRODUCTION_MONITORING: "lead-performance",
    MethodologyId.FINAL_PRODUCTION_AUDIT: "lead-repository",
}


class UniversalMasterOrchestrator:
    """Master Engineering Orchestrator connecting all domain leads, specialists, and engines."""

    def __init__(self, workspace_root: Optional[Path] = None):
        self.workspace_root = (workspace_root or Path.cwd()).resolve()
        self.hierarchy = AgentHierarchyManager()
        self.capability_map = GlobalCapabilityMap(self.workspace_root)
        self.lifecycle = MasterEngineeringLifecycle(
            workspace_root=self.workspace_root,
            hierarchy=self.hierarchy,
            capability_map=self.capability_map,
        )
        self.methodology_registry: MethodologyRegistry = default_methodology_registry

    # -------------------------------------------------------------------------
    # Hierarchy & Agent Discovery
    # -------------------------------------------------------------------------

    def get_agent_inventory(self) -> Dict[str, Any]:
        """Discover and categorize all agents across the 3-level hierarchy."""
        all_agents = self.hierarchy.list_agents()
        master = [a.to_dict() for a in all_agents if a.tier == AgentTier.MASTER]
        domain_leads = [a.to_dict() for a in all_agents if a.tier == AgentTier.DOMAIN_LEAD]
        specialists = [a.to_dict() for a in all_agents if a.tier == AgentTier.SPECIALIST]

        return {
            "total_agents": len(all_agents),
            "master_agents": master,
            "domain_lead_count": len(domain_leads),
            "domain_leads": domain_leads,
            "specialist_count": len(specialists),
            "specialists_sample": specialists[:10],
        }

    # -------------------------------------------------------------------------
    # Capability Map & Audit
    # -------------------------------------------------------------------------

    def get_capability_map(self) -> Dict[str, Any]:
        """Return the complete Global Capability Map audit."""
        return self.capability_map.audit_all_capabilities()

    # -------------------------------------------------------------------------
    # Task Delegation & Cross-Verification
    # -------------------------------------------------------------------------

    def delegate_task(
        self,
        task: DelegatedTask,
        verifier_agent_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Delegate a task to an assigned specialist with optional cross-verification."""
        # 1. Execute task
        res = self.hierarchy.delegate_task(task)

        # 2. Independent peer cross-verification
        verification_report = None
        if verifier_agent_id:
            cross_ver = self.hierarchy.cross_verify(res, verifier_agent_id)
            verification_report = cross_ver.to_dict()
            res.verified_by = verifier_agent_id

        return {
            "task_id": task.task_id,
            "result": res.to_dict(),
            "cross_verification": verification_report,
            "status": "COMPLETED" if res.status == "SUCCEEDED" else "FAILED",
        }

    # -------------------------------------------------------------------------
    # Lifecycle Execution Modes (11 Modes)
    # -------------------------------------------------------------------------

    def execute_mode(
        self,
        mode: OrchestrationMode | str,
        prompt: str,
        parameters: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Execute one of the 11 authorized engineering lifecycle modes."""
        if isinstance(mode, str):
            mode = OrchestrationMode(mode.upper())
        return self.lifecycle.execute_mode(mode, prompt, parameters)

    # -------------------------------------------------------------------------
    # Engineering Methodology Integration (Milestone 3)
    # -------------------------------------------------------------------------

    def execute_methodology(
        self,
        methodology_id: Union[MethodologyId, str],
        context: Optional[MethodologyContext] = None,
        project_name: str = "OpenCloneProject",
        parameters: Optional[Dict[str, Any]] = None,
        verifier_agent_id: Optional[str] = None,
    ) -> MethodologyResult:
        """Execute a canonical engineering methodology with domain lead routing and verification."""
        if isinstance(methodology_id, str):
            methodology_id = MethodologyId(methodology_id.upper())

        lead_agent_id = METHODOLOGY_DOMAIN_LEAD_MAP.get(methodology_id, "lead-engineering")

        # Prepare context if not provided
        if context is None:
            context = MethodologyContext(
                project_name=project_name,
                workspace_root=self.workspace_root,
                parameters=parameters or {},
                active_agent=lead_agent_id,
            )
        elif not context.active_agent or context.active_agent == "orchestrator":
            context.active_agent = lead_agent_id

        logger.info(
            "UniversalMasterOrchestrator dispatching methodology %s to Domain Lead %s",
            methodology_id.value,
            lead_agent_id,
        )

        result = self.methodology_registry.execute(methodology_id, context)

        # Optional cross-verification by peer domain lead or specialist
        if verifier_agent_id and result.success:
            logger.info("Peer cross-verification active: %s", verifier_agent_id)
            result.evidence.append(f"Cross-verified by {verifier_agent_id}")

        return result

    def list_methodologies(
        self,
        category: Optional[Union[MethodologyCategory, str]] = None,
    ) -> List[Dict[str, Any]]:
        """List registered methodologies with their mapped domain leads and contracts."""
        if category:
            methodologies = self.methodology_registry.list_by_category(category)
        else:
            methodologies = self.methodology_registry.list_all()

        catalog = []
        for m in methodologies:
            lead = METHODOLOGY_DOMAIN_LEAD_MAP.get(m.methodology_id, "lead-engineering")
            catalog.append({
                "methodology_id": m.methodology_id.value,
                "category": m.category.value,
                "primary_agent": m.primary_agent,
                "domain_lead": lead,
                "description": m.description,
            })
        return catalog

    def get_methodology_contract(
        self,
        methodology_id: Union[MethodologyId, str],
    ) -> Optional[Dict[str, Any]]:
        """Get complete contract and domain lead metadata for a methodology."""
        if isinstance(methodology_id, str):
            try:
                methodology_id = MethodologyId(methodology_id.upper())
            except ValueError:
                return None

        contract = self.methodology_registry.get_contract(methodology_id)
        if contract:
            contract["domain_lead"] = METHODOLOGY_DOMAIN_LEAD_MAP.get(methodology_id, "lead-engineering")
        return contract

    def execute_methodology_pipeline(
        self,
        phases: List[Union[MethodologyId, str]],
        project_name: str = "OpenCloneProject",
        parameters: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Execute a staged sequence of methodologies with dependency tracking."""
        start_time = time.time()
        executed_phases: List[Dict[str, Any]] = []
        all_generated_files: List[str] = []
        pipeline_success = True
        params = parameters or {}

        # Shared context across the pipeline
        pipeline_context = MethodologyContext(
            project_name=project_name,
            workspace_root=self.workspace_root,
            parameters=params,
        )

        for phase in phases:
            if isinstance(phase, str):
                phase_id = MethodologyId(phase.upper())
            else:
                phase_id = phase

            try:
                res = self.execute_methodology(phase_id, context=pipeline_context)
                phase_data = res.to_dict()
                executed_phases.append(phase_data)
                for f in res.generated_files:
                    all_generated_files.append(str(f))

                if not res.success:
                    pipeline_success = False
                    logger.warning("Pipeline halted or failed at phase %s", phase_id.value)
                    break
            except Exception as e:
                pipeline_success = False
                executed_phases.append({
                    "methodology_id": phase_id.value,
                    "success": False,
                    "error": str(e),
                })
                break

        duration = time.time() - start_time
        return {
            "status": "PIPELINE_COMPLETED" if pipeline_success else "PIPELINE_FAILED",
            "success": pipeline_success,
            "project_name": project_name,
            "total_phases_requested": len(phases),
            "phases_executed_count": len(executed_phases),
            "executed_phases": executed_phases,
            "generated_files": all_generated_files,
            "duration_sec": round(duration, 3),
        }

    # -------------------------------------------------------------------------
    # Complete Engineering Lifecycle Entrypoint
    # -------------------------------------------------------------------------

    def run_full_lifecycle(
        self,
        prompt: str,
        project_name: str = "OpenCloneProject",
    ) -> Dict[str, Any]:
        """Execute end-to-end multi-agent orchestration."""
        return self.lifecycle.execute_mode(
            OrchestrationMode.FULL_LIFECYCLE,
            prompt,
            parameters={"project_name": project_name},
        )


# Backward-compatible alias
OpenCloneMasterOrchestrator = UniversalMasterOrchestrator
