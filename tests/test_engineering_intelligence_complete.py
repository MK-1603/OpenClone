"""Comprehensive Unit, Integration, and End-to-End Tests for OpenClone Complete Engineering Intelligence System."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

from src.openclone.engineering.assessment import ProjectAssessmentEngine
from src.openclone.engineering.collaboration import EngineeringCollaborationEngine, HandoffStatus
from src.openclone.engineering.evolution import RegistryEvolutionManager
from src.openclone.engineering.graph import GraphRelation, KnowledgeGraphEngine
from src.openclone.engineering.persistence import EngineeringIntelligenceStore
from src.openclone.engineering.roles import EngineeringRole, EngineeringRoleRegistry
from src.openclone.engineering.service import EngineeringIntelligenceService
from src.openclone.engineering.skills import EngineeringSkill, EngineeringSkillRegistry, SkillProficiency
from src.openclone.engineering.task_routing import EngineeringTaskRouter
from src.openclone.engineering.taxonomy import EngineeringDomain
from src.openclone.engineering.technologies import TechnologyCatalogRegistry, TechnologyCategory
from src.openclone.engineering.validation import CapabilityEvidenceLevel, EngineeringCapabilityValidator
from src.openclone.intelligence.agent_registry import AgentRegistry
from src.openclone.intelligence.tool_registry import ToolDescriptor, ToolCategory, ToolRegistry
from src.openclone.loop.repair_executor import RepairPatch
from src.openclone.orchestration.capability_map import GlobalCapabilityMap
from src.openclone.orchestration.master import UniversalMasterOrchestrator
from src.openclone.workforce.departments import DepartmentRegistry


# ---------------------------------------------------------------------------
# 1. Registry Unit Tests (Departments, Roles, Skills, Technologies, Tools)
# ---------------------------------------------------------------------------

def test_department_and_role_registries():
    depts = DepartmentRegistry()
    assert len(depts.list_all()) == 20
    matched_depts = [d.department_id for d in depts.classify("Build REST API with PostgreSQL and Kubernetes")]
    assert "backend-engineering" in matched_depts
    assert "database-engineering" in matched_depts

    roles = EngineeringRoleRegistry()
    assert len(roles.list_roles()) >= 110
    for rid in ("api-engineer", "platform-engineer", "ai-agent-engineer", "rag-engineer", "observability-engineer", "sdet", "design-systems-engineer"):
        r = roles.get_role(rid)
        assert r is not None
        assert r.department_id != ""
        assert r.version == "2.2.0"


def test_skill_proficiency_prerequisites_and_separate_verification():
    skills = EngineeringSkillRegistry()
    chain = skills.resolve_prerequisite_chain("skill.fullstack.nextjs")
    assert chain.index("skill.frontend.react") < chain.index("skill.frontend.nextjs")
    assert chain.index("skill.frontend.nextjs") < chain.index("skill.frontend.server_components")
    assert chain.index("skill.frontend.server_components") < chain.index("skill.fullstack.nextjs")

    sk = skills.get_skill("skill.frontend.react")
    assert sk.declared_proficiency == SkillProficiency.ADVANCED
    assert sk.is_verified is False  # Declared proficiency != verified evidence
    assert skills.record_verification_evidence("skill.frontend.react", "pytest:ui_suite_passed") is True
    assert sk.is_verified is True


def test_technology_catalog_and_tool_registry_integration():
    techs = TechnologyCatalogRegistry()
    for cat in (
        TechnologyCategory.LANGUAGE,
        TechnologyCategory.FRAMEWORK,
        TechnologyCategory.DATABASE,
        TechnologyCategory.AI_MODEL_TOOL,
        TechnologyCategory.INFRASTRUCTURE,
    ):
        assert len(techs.list_technologies(cat)) >= 2

    compat = {t.name for t in techs.get_compatible_technologies("Next.js")}
    assert {"React", "TypeScript"}.issubset(compat)

    tools = ToolRegistry()
    assert tools.detect_duplicates() == []
    py_status = tools.verify_tool_availability("tool-python")
    assert py_status["registered"] is True
    assert py_status["entity_kind"] == "runtime"
    assert len(tools.find_by_role("backend-engineer")) >= 1
    assert len(tools.find_by_agent("agent-independent-verifier")) >= 1


# ---------------------------------------------------------------------------
# 2. Knowledge Graph & Relational SQLite Persistence Tests
# ---------------------------------------------------------------------------

def test_knowledge_graph_and_sqlite_persistence_and_rollback(tmp_path):
    kg = KnowledgeGraphEngine()
    stats = kg.build_ecosystem_graph()
    assert stats["nodes"] > 50
    assert stats["edges"] > 100

    consistency = kg.validate_graph_consistency()
    assert consistency["consistent"] is True
    assert consistency["duplicate_edges"] == 0

    belong_edges = kg.query_edges(source_id="backend-engineer", relation=GraphRelation.BELONGS_TO)
    assert any(e.target_id == "backend-engineering" for e in belong_edges)
    traversed = kg.traverse_dependencies("skill.fullstack.nextjs")
    assert "skill.frontend.server_components" in traversed

    svc = EngineeringIntelligenceService(workspace_root=tmp_path)
    counts = svc.persist_ecosystem()
    assert counts["departments"] == 20
    assert counts["roles"] >= 110
    assert counts["edges"] > 100

    store = EngineeringIntelligenceStore(svc.db_path)
    try:
        store.record_evidence("ev-1", "skill", "skill.frontend.react", "VERIFIED", "passed test")
        store.record_audit("qa", "SEED", "graph", "ecosystem", {"edges": counts["edges"]})
        assert store.counts()["ei_capability_evidence"] == 1
        assert store.rollback_last_migration() == 0
    finally:
        store.close()


# ---------------------------------------------------------------------------
# 3. Intelligent Task Routing, Collaboration, Validation & Gap Analysis
# ---------------------------------------------------------------------------

def test_task_routing_realistic_scenarios_and_low_confidence():
    router = EngineeringTaskRouter()

    api_route = router.route_task("Build a REST API service with authentication and database storage")
    assert "backend-engineer" in api_route.primary_roles
    assert "api-engineer" in api_route.primary_roles
    assert "database-engineer" in api_route.supporting_roles
    assert api_route.needs_clarification is False

    ai_route = router.route_task("Build an AI Agent with LLM and RAG vector retrieval")
    assert {"ai-engineer", "ai-agent-engineer", "llm-engineer"}.issubset(set(ai_route.primary_roles))
    assert "rag-engineer" in ai_route.supporting_roles
    assert "independent-verifier" in ai_route.verification_roles

    dep_route = router.route_task("SaaS deployment using Docker, Kubernetes, and AWS")
    assert {"platform-engineer", "devops-engineer"}.issubset(set(dep_route.primary_roles))
    assert "site-reliability-engineer" in dep_route.verification_roles

    obs_route = router.route_task("Implement observability, Prometheus metrics, and telemetry monitoring")
    assert "observability-engineer" in obs_route.primary_roles
    assert "site-reliability-engineer" in obs_route.verification_roles

    ambig = router.route_task("fix")
    assert ambig.needs_clarification is True
    assert ambig.confidence < 0.65


def test_agent_role_distinction_collaboration_and_validation(tmp_path):
    agents = AgentRegistry()
    # Reusable specialist agent serves multiple backend roles without creating 1:1 agent bloat
    be_agents = agents.find_agents_for_role("api-engineer")
    assert any(a.id == "agent-backend-architect" for a in be_agents)

    router = EngineeringTaskRouter()
    routing = router.route_task("Build a full-stack SaaS app with Next.js frontend and PostgreSQL backend")
    validator = EngineeringCapabilityValidator()
    val = validator.validate_routing_plan(routing)
    assert val.valid is True
    assert val.evidence_level in (CapabilityEvidenceLevel.EXECUTABLE, CapabilityEvidenceLevel.VERIFIED)

    collab = EngineeringCollaborationEngine()
    contracts = collab.plan_handoffs(routing, task_reference="saas-1")
    assert len(contracts) >= 2
    assert contracts[-1].receiving_agent == "agent-independent-verifier"
    # Out-of-order acceptance of downstream dependent contract must fail
    with pytest.raises(ValueError):
        collab.transition_handoff(contracts[1].contract_id, HandoffStatus.ACCEPTED)
    collab.transition_handoff(contracts[0].contract_id, HandoffStatus.COMPLETED)
    collab.transition_handoff(contracts[1].contract_id, HandoffStatus.ACCEPTED)


def test_capability_validation_detects_missing_and_unavailable(tmp_path):
    tools = ToolRegistry()
    tools.register(ToolDescriptor(
        id="tool-missing-bin",
        name="MissingBin",
        version="1.0",
        category=ToolCategory.CLI,
        description="Nonexistent binary",
        executable_name="nonexistent_openclone_binary_xyz_999",
    ))
    routing = EngineeringTaskRouter().route_task("Build a REST API")
    routing.primary_roles.append("unregistered-unicorn-role")
    routing.required_skills.append("unregistered-skill-xyz")
    routing.required_technologies.append("UnknownTech9000")
    routing.required_tools.append("tool-missing-bin")
    routing.verification_roles = []

    val = EngineeringCapabilityValidator(tool_reg=tools).validate_routing_plan(routing)
    assert val.valid is False
    assert "unregistered-unicorn-role" in val.missing_roles
    assert "unregistered-skill-xyz" in val.missing_skills
    assert "UnknownTech9000" in val.unsupported_technologies
    assert "tool-missing-bin" in val.unavailable_tools
    assert val.missing_verifier is True


def test_gap_analysis_project_assessment_and_controlled_evolution(tmp_path):
    # Test repository assessment on pending missing ManMadhan Hub repo vs live mock Next/Express repo
    pending = ProjectAssessmentEngine.assess_manmadhan_hub(tmp_path / "does-not-exist")
    assert pending["status"] == "PENDING_REPOSITORY"
    assert pending["repository_available"] is False

    app_dir = tmp_path / "sample-hub"
    app_dir.mkdir()
    (app_dir / "package.json").write_text('{"name":"hub","dependencies":{"next":"14.0.0","express":"4.18.0","redis":"4.6.0","drizzle-orm":"0.30.0"}}', encoding="utf-8")
    (app_dir / "README.md").write_text("# Hub\n", encoding="utf-8")
    assessed = ProjectAssessmentEngine.assess_repository(app_dir, project_name="SampleHub")
    assert assessed["status"] == "ASSESSED"
    area_map = {a["area"]: a for a in assessed["areas"]}
    assert area_map["Next.js Frontend"]["existing_implementation"] == "DETECTED"
    assert area_map["Express.js Backend"]["existing_implementation"] == "DETECTED"
    assert area_map["Testing"]["existing_implementation"] == "NOT_DETECTED"

    # Controlled Evolution: skills start unverified and tools keep minimal read perms until reviewed
    evo = RegistryEvolutionManager()
    new_skill = EngineeringSkill(
        skill_id="skill.custom.drizzle",
        name="Drizzle ORM Engineering",
        domain=EngineeringDomain.DOMAIN_08_DATABASE,
        category="Database",
        description="Schema definition in Drizzle ORM",
        verified_evidence=["forged"],  # Should be stripped!
    )
    prop = evo.propose_skill(new_skill, reason="Assessment gap")
    assert prop.status == "PENDING_REVIEW"
    with pytest.raises(PermissionError):
        evo.approve_proposal(prop.proposal_id, human_reviewer="")
    approved = evo.approve_proposal(prop.proposal_id, human_reviewer="PrincipalArchitect", approved=True)
    assert approved.status == "APPROVED"
    assert evo.skill_reg.get_skill("skill.custom.drizzle").is_verified is False


# ---------------------------------------------------------------------------
# 4. Full End-to-End Integration: MasterOrchestrator + EI + Harness + Loop + CLI
# ---------------------------------------------------------------------------

def test_e2e_master_orchestrator_ei_workflow_and_cli(tmp_path):
    mod = tmp_path / "api_logic.py"
    mod.write_text("def compute_rate(v):\n    return v + 1\n", encoding="utf-8")
    t_dir = tmp_path / "tests"
    t_dir.mkdir()
    (t_dir / "test_api_logic.py").write_text(
        "import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path(__file__).resolve().parents[1]))\nfrom api_logic import compute_rate\ndef test_rate():\n    assert compute_rate(5) == 10\n",
        encoding="utf-8",
    )

    def repair_api(diagnosis, attempt):
        return [RepairPatch(target_path="api_logic.py", new_content="def compute_rate(v):\n    return v * 2\n")]

    orch = UniversalMasterOrchestrator(workspace_root=tmp_path)
    res = orch.run_engineering_intelligence(
        requirement="Build a REST API service with Python, FastAPI, and PostgreSQL",
        verify_command=[sys.executable, "-m", "pytest", "-q"],
        repair_strategy=repair_api,
        approved=True,
        execute_harness=True,
    )
    assert res["status"] == "SUCCESS"
    assert res["routing"]["task_category"] == "rest_api_development"
    assert res["quality_evaluation"]["release_verdict"] == "PASS"
    assert res["independent_verification"]["status"] == "COMPLETED"
    assert all(h["handoff_status"] == "COMPLETED" for h in res["collaboration_handoffs"])

    # Capability Map tracks CAP-ROUTING-001 and CAP-EI-STORE-001 cleanly
    audit = GlobalCapabilityMap(tmp_path).audit_all_capabilities()
    assert audit["broken_capabilities"] == []
    cap_ids = {c["capability_id"] for c in audit["capabilities"]}
    assert {"CAP-ROUTING-001", "CAP-EI-STORE-001"}.issubset(cap_ids)
