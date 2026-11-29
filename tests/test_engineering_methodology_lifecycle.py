"""Comprehensive test suite for OpenClone 20 Engineering Methodologies lifecycle."""
from __future__ import annotations

import tempfile
from pathlib import Path
import pytest

from src.openclone.engineering.methodology import (
    BaseMethodology,
    MethodologyCategory,
    MethodologyContext,
    MethodologyId,
    MethodologyRegistry,
    MethodologyResult,
    default_methodology_registry,
)


def test_registry_completeness():
    """Verify all 20 methodologies are registered across the 4 lifecycle categories."""
    all_methodologies = default_methodology_registry.list_all()
    assert len(all_methodologies) == 20

    foundation = default_methodology_registry.list_by_category(MethodologyCategory.FOUNDATION)
    assert len(foundation) == 6

    development = default_methodology_registry.list_by_category(MethodologyCategory.DEVELOPMENT)
    assert len(development) == 5

    quality = default_methodology_registry.list_by_category(MethodologyCategory.QUALITY)
    assert len(quality) == 6

    operations = default_methodology_registry.list_by_category(MethodologyCategory.OPERATIONS)
    assert len(operations) == 3


def test_registry_retrieval_and_contracts():
    """Verify methodology retrieval by enum, by string, and contract introspection."""
    # Enum lookup
    prd_m = default_methodology_registry.get(MethodologyId.PRD_CREATION)
    assert prd_m is not None
    assert prd_m.methodology_id == MethodologyId.PRD_CREATION

    # String lookup
    deploy_m = default_methodology_registry.get("deployment_setup")
    assert deploy_m is not None
    assert deploy_m.methodology_id == MethodologyId.DEPLOYMENT_SETUP

    # Non-existent lookup
    assert default_methodology_registry.get("non_existent_methodology") is None

    # Contract introspection
    contract = default_methodology_registry.get_contract(MethodologyId.SECURITY_AUDIT)
    assert contract is not None
    assert contract["methodology_id"] == "SECURITY_AUDIT"
    assert contract["category"] == "QUALITY"
    assert "@agent:" in contract["primary_agent"]


def test_foundation_methodologies_execution():
    """Verify execution of Foundation methodologies (1-6)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        ctx = MethodologyContext(
            project_name="E-Commerce Pro",
            workspace_root=root,
            description="Modern cloud-native shopping platform",
            parameters={"target": "cloud", "auth": "jwt"},
        )

        # 1. PRD Creation
        res_prd = default_methodology_registry.execute(MethodologyId.PRD_CREATION, ctx)
        assert res_prd.success
        assert (root / "docs" / "PRD.md").is_file() or (root / "PRD.md").is_file()
        assert MethodologyId.DESIGN_SPEC in res_prd.next_recommended_phases

        # 2. Design Spec
        res_design = default_methodology_registry.execute(MethodologyId.DESIGN_SPEC, ctx)
        assert res_design.success
        assert (root / "docs" / "DESIGN.md").is_file() or (root / "DESIGN.md").is_file()

        # 3. Architecture Design & TRD
        res_arch = default_methodology_registry.execute(MethodologyId.ARCHITECTURE_DESIGN, ctx)
        assert res_arch.success
        assert (root / "docs" / "ARCHITECTURE.md").is_file() or (root / "ARCHITECTURE.md").is_file()
        assert (root / "docs" / "TRD.md").is_file() or (root / "TRD.md").is_file()

        # 4. Database Design
        res_db = default_methodology_registry.execute(MethodologyId.DATABASE_DESIGN, ctx)
        assert res_db.success
        assert (root / "docs" / "DATABASE.md").is_file() or (root / "DATABASE.md").is_file()

        # 5. API Spec
        res_api = default_methodology_registry.execute(MethodologyId.API_SPEC, ctx)
        assert res_api.success
        assert (root / "docs" / "API.md").is_file() or (root / "API.md").is_file()

        # 6. Agents Spec
        res_agents = default_methodology_registry.execute(MethodologyId.AGENTS_SPEC, ctx)
        assert res_agents.success
        assert (root / "docs" / "AGENTS.md").is_file() or (root / "AGENTS.md").is_file()


def test_development_methodologies_execution():
    """Verify execution of Development methodologies (7-11)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        ctx = MethodologyContext(
            project_name="E-Commerce Pro",
            workspace_root=root,
            description="Modern cloud-native shopping platform",
        )

        for mid in [
            MethodologyId.IMPLEMENTATION_PLANNING,
            MethodologyId.PROJECT_SETUP,
            MethodologyId.FEATURE_DEVELOPMENT,
            MethodologyId.DATABASE_BACKEND_CONNECTION,
            MethodologyId.AUTH_AUTHORIZATION,
        ]:
            res = default_methodology_registry.execute(mid, ctx)
            assert res.success
            assert res.category == MethodologyCategory.DEVELOPMENT
            assert isinstance(res.to_dict(), dict)


def test_quality_methodologies_execution():
    """Verify execution of Quality methodologies (12-17)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        ctx = MethodologyContext(
            project_name="E-Commerce Pro",
            workspace_root=root,
            description="Modern cloud-native shopping platform",
        )

        for mid in [
            MethodologyId.MCP_CONNECTION,
            MethodologyId.EXTERNAL_API_INTEGRATION,
            MethodologyId.TESTING_QA,
            MethodologyId.DEBUGGING_RCA,
            MethodologyId.SECURITY_AUDIT,
            MethodologyId.CODE_REVIEW_REFACTORING,
        ]:
            res = default_methodology_registry.execute(mid, ctx)
            assert res.success
            assert res.category == MethodologyCategory.QUALITY
            assert len(res.evidence) > 0


def test_operations_methodologies_execution():
    """Verify execution of Operations methodologies (18-20)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        # Create minimal docs so audit can verify
        (root / "PRD.md").write_text("# PRD", encoding="utf-8")
        (root / "DESIGN.md").write_text("# DESIGN", encoding="utf-8")
        (root / "ARCHITECTURE.md").write_text("# ARCHITECTURE", encoding="utf-8")

        ctx = MethodologyContext(
            project_name="E-Commerce Pro",
            workspace_root=root,
            description="Modern cloud-native shopping platform",
            parameters={"generate_templates": True},
        )

        # 18. Deployment Setup
        res_deploy = default_methodology_registry.execute(MethodologyId.DEPLOYMENT_SETUP, ctx)
        assert res_deploy.success
        assert (root / "Dockerfile").is_file()

        # 19. Production Monitoring
        res_mon = default_methodology_registry.execute(MethodologyId.PRODUCTION_MONITORING, ctx)
        assert res_mon.success
        assert res_mon.status == "OBSERVABILITY_READY"

        # 20. Final Production Audit
        res_audit = default_methodology_registry.execute(MethodologyId.FINAL_PRODUCTION_AUDIT, ctx)
        assert res_audit.success
        assert res_audit.status == "RELEASE_APPROVED"
        assert "immutable_digest" in res_audit.artifacts["audit_checklist"]
        assert len(res_audit.next_recommended_phases) == 0


def test_archetype_sizing_and_content_customization():
    """Verify detailed, formatted, tailored documentation generation across MINI, MOBILE, and AI archetypes."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)

        # 1. Test AI Archetype
        ctx_ai = MethodologyContext(
            project_name="Autonomous Agent Swarm",
            workspace_root=root / "ai_proj",
            description="Multi-agent reasoning with RAG vector search and LLM routing",
            parameters={"app_type": "AI"},
        )
        res_ai = default_methodology_registry.execute(MethodologyId.PRD_CREATION, ctx_ai)
        assert res_ai.success
        ai_prd = (root / "ai_proj" / "docs" / "PRD.md").read_text(encoding="utf-8")
        assert "AI & Agentic Swarm Archetype" in ai_prd
        assert "FR-001: Multi-Modal Prompt Ingestion" in ai_prd
        assert "Time-To-First-Token" in ai_prd

        # 2. Test Mobile Archetype
        ctx_mobile = MethodologyContext(
            project_name="ShopMobile",
            workspace_root=root / "mobile_proj",
            description="Cross-platform iOS and Android mobile store",
            parameters={"app_type": "MOBILE"},
        )
        res_mobile = default_methodology_registry.execute(MethodologyId.PRD_CREATION, ctx_mobile)
        assert res_mobile.success
        mobile_prd = (root / "mobile_proj" / "docs" / "PRD.md").read_text(encoding="utf-8")
        assert "Mobile Application Archetype" in mobile_prd
        assert "Biometric & Token-Based Authentication" in mobile_prd
        assert "Frame rendering budget: 16.6ms" in mobile_prd

        # 3. Test Mini Archetype
        ctx_mini = MethodologyContext(
            project_name="GitQuick",
            workspace_root=root / "mini_proj",
            description="Ultra-fast CLI git status helper utility",
            parameters={"app_type": "MINI"},
        )
        res_mini = default_methodology_registry.execute(MethodologyId.PRD_CREATION, ctx_mini)
        assert res_mini.success
        mini_prd = (root / "mini_proj" / "docs" / "PRD.md").read_text(encoding="utf-8")
        assert "Mini / Utility Archetype" in mini_prd
        assert "Execution latency < 50ms" in mini_prd

