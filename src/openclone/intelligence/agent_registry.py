"""OpenClone Universal AgentRegistry for specialized engineering agents, collaboration, and delegation."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional, Set


class AgentTier(str, Enum):
    ORCHESTRATOR = "orchestrator"
    SPECIALIST = "specialist"
    VERIFIER = "verifier"
    AUDITOR = "auditor"


class AgentStatus(str, Enum):
    IDLE = "IDLE"
    ASSIGNED = "ASSIGNED"
    EXECUTING = "EXECUTING"
    AWAITING_INPUT = "AWAITING_INPUT"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


@dataclass
class AgentDescriptor:
    """Specification of a specialized engineering agent."""
    id: str
    name: str
    department: str
    tier: AgentTier
    role_description: str
    capabilities: List[str] = field(default_factory=list)
    primary_skills: List[str] = field(default_factory=list)
    secondary_skills: List[str] = field(default_factory=list)
    allowed_tools: List[str] = field(default_factory=list)
    supported_adapters: List[str] = field(default_factory=lambda: ["antigravity", "claude-code", "codex", "chatgpt"])
    prompt_path: Optional[str] = None
    status: AgentStatus = AgentStatus.IDLE
    current_task: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


class AgentRegistry:
    """Central registry tracking specialized engineering agents across all 20 departments."""

    def __init__(self):
        self._agents: Dict[str, AgentDescriptor] = {}
        self._populate_canonical_agents()

    def register(self, agent: AgentDescriptor) -> None:
        self._agents[agent.id] = agent

    def get(self, agent_id: str) -> Optional[AgentDescriptor]:
        return self._agents.get(agent_id)

    def list_all(self, department: Optional[str] = None) -> List[AgentDescriptor]:
        agents = list(self._agents.values())
        if department:
            agents = [a for a in agents if a.department.lower() == department.lower()]
        return sorted(agents, key=lambda a: a.id)

    def find_by_capability(self, capability: str) -> List[AgentDescriptor]:
        """Find agents providing a specific capability."""
        cap_lower = capability.lower()
        matches = []
        for a in self._agents.values():
            if any(cap_lower in c.lower() for c in a.capabilities):
                matches.append(a)
        return matches

    def assign_task(self, agent_id: str, task_description: str) -> bool:
        """Assign a task and transition agent to ASSIGNED status."""
        agent = self.get(agent_id)
        if not agent:
            return False
        agent.status = AgentStatus.ASSIGNED
        agent.current_task = task_description
        return True

    def complete_task(self, agent_id: str) -> bool:
        agent = self.get(agent_id)
        if not agent:
            return False
        agent.status = AgentStatus.COMPLETED
        agent.current_task = None
        return True

    def _populate_canonical_agents(self) -> None:
        canonical_agents = [
            AgentDescriptor(
                id="agent-project-intelligence-architect",
                name="Project Intelligence Architect",
                department="Software Architecture",
                tier=AgentTier.ORCHESTRATOR,
                role_description="Sovereign master orchestrator coordinating intelligence, sets A-D, UI ecosystem governance, and approvals.",
                capabilities=["requirements_refinement", "system_decomposition", "sets_a_to_d_synthesis", "ui_ecosystem_architecture_review"],
                primary_skills=["skill-architecture-design", "skill-ponytail-discipline"],
                secondary_skills=["skill-ui-ecosystem-intelligence"],
                allowed_tools=["tool-git", "tool-openclone-mcp"],
            ),
            AgentDescriptor(
                id="agent-frontend-craftsman",
                name="Frontend Craftsman & UI Engineer",
                department="Frontend Engineering",
                tier=AgentTier.SPECIALIST,
                role_description="Builds high-craft, deliberate frontend user interfaces via centralized UI Intelligence strictly avoiding AI slop.",
                capabilities=["component_crafting", "responsive_layout", "accessible_forms", "tactile_motion", "ui_ecosystem_integration"],
                primary_skills=["skill-hallmark-frontend", "skill-taste-intelligence", "skill-ui-ecosystem-intelligence"],
                allowed_tools=["tool-openclone-mcp"],
            ),
            AgentDescriptor(
                id="agent-uiux-auditor",
                name="UI/UX Quality & Taste Auditor",
                department="UI/UX Engineering",
                tier=AgentTier.AUDITOR,
                role_description="Audits visual hierarchy, spacing, contrast, WCAG AAA compliance, UI previews, and design tokens.",
                capabilities=["design_audit", "contrast_testing", "token_verification", "spacing_calibration", "ui_preview_comparison"],
                primary_skills=["skill-impeccable-uiux", "skill-taste-intelligence"],
                secondary_skills=["skill-ui-ecosystem-intelligence"],
                allowed_tools=["tool-openclone-mcp"],
            ),
            AgentDescriptor(
                id="agent-backend-architect",
                name="Backend & Distributed Systems Architect",
                department="Backend Engineering",
                tier=AgentTier.SPECIALIST,
                role_description="Designs robust APIs, database models, caching strategies, and event architectures.",
                capabilities=["api_design", "database_modeling", "idempotency", "rate_limiting"],
                primary_skills=["skill-architecture-design"],
                allowed_tools=["tool-openclone-mcp", "tool-python"],
            ),
            AgentDescriptor(
                id="agent-ml-engineer",
                name="Machine Learning & Deep Learning Specialist",
                department="Machine Learning Engineering",
                tier=AgentTier.SPECIALIST,
                role_description="Evaluates, trains, and integrates ML algorithms from linear models to Transformers.",
                capabilities=["model_selection", "feature_engineering", "hyperparameter_tuning", "inference_optimization"],
                primary_skills=["skill-machine-learning-intelligence"],
                allowed_tools=["tool-python", "tool-openclone-mcp"],
            ),
            AgentDescriptor(
                id="agent-codebase-intelligence",
                name="Codebase Knowledge & AST Analyst",
                department="Codebase Intelligence",
                tier=AgentTier.SPECIALIST,
                role_description="Indexes ASTs, builds dependency graphs, and runs change impact analysis.",
                capabilities=["ast_parsing", "graph_construction", "impact_analysis", "dead_code_detection"],
                primary_skills=["skill-graphify-knowledge-graph"],
                allowed_tools=["tool-graphify-engine", "tool-openclone-mcp"],
            ),
            AgentDescriptor(
                id="agent-research-intelligence",
                name="Research & Web Intelligence Analyst",
                department="Research Intelligence",
                tier=AgentTier.SPECIALIST,
                role_description="Extracts recent technical trends and scrapes verified documentation sources.",
                capabilities=["recency_search", "developer_sentiment_analysis", "resilient_scraping"],
                primary_skills=["skill-last30days-research", "skill-scrapling-web-intelligence"],
                allowed_tools=["tool-scrapling-crawler", "tool-openclone-mcp"],
            ),
            AgentDescriptor(
                id="agent-reverse-engineer",
                name="Controlled Reverse Engineering Specialist",
                department="Reverse Engineering",
                tier=AgentTier.SPECIALIST,
                role_description="Performs authorized static and runtime analysis of software components.",
                capabilities=["binary_inspection", "runtime_tracing", "security_boundary_audit"],
                primary_skills=["skill-rea-reverse-engineering"],
                allowed_tools=["tool-rea-disassembler", "tool-openclone-mcp"],
            ),
            AgentDescriptor(
                id="agent-technical-writer",
                name="Documentation & Visual Architect",
                department="Technical Documentation",
                tier=AgentTier.SPECIALIST,
                role_description="Authors clear, humanized prose specifications and Mermaid technical diagrams.",
                capabilities=["natural_documentation", "architecture_diagrams", "spec_standardization"],
                primary_skills=["skill-humanizer-docs", "skill-diagram-design"],
                allowed_tools=["tool-mermaid-cli", "tool-openclone-mcp"],
            ),
            AgentDescriptor(
                id="agent-independent-verifier",
                name="Independent Verification Lead (Goldfish)",
                department="Quality Assurance",
                tier=AgentTier.VERIFIER,
                role_description="Validates disk evidence, UI security/license scans, and test outputs without confirmation bias.",
                capabilities=["zero_speculation_audit", "test_execution_verification", "tamper_proof_checks", "ui_security_license_gate"],
                primary_skills=["skill-ponytail-discipline"],
                secondary_skills=["skill-ui-ecosystem-intelligence"],
                allowed_tools=["tool-git", "tool-python", "tool-openclone-mcp"],
            ),
        ]
        for a in canonical_agents:
            self.register(a)
