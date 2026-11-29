"""Test suite for Milestone 3: Master Orchestrator, Domain Leads, and Methodology Integration."""
from __future__ import annotations

import tempfile
from pathlib import Path
import pytest

from src.openclone.engineering.methodology import (
    MethodologyCategory,
    MethodologyId,
)
from src.openclone.orchestration import (
    METHODOLOGY_DOMAIN_LEAD_MAP,
    OpenCloneMasterOrchestrator,
    UniversalMasterOrchestrator,
)


def test_orchestrator_backward_compatible_alias():
    """Verify OpenCloneMasterOrchestrator is an alias for UniversalMasterOrchestrator."""
    assert OpenCloneMasterOrchestrator is UniversalMasterOrchestrator
    orchestrator = OpenCloneMasterOrchestrator()
    assert isinstance(orchestrator, UniversalMasterOrchestrator)


def test_orchestrator_methodology_catalog_and_domain_leads():
    """Verify orchestrator lists all 20 methodologies mapped to canonical domain leads."""
    orchestrator = UniversalMasterOrchestrator()
    all_methodologies = orchestrator.list_methodologies()
    assert len(all_methodologies) == 20

    # Verify domain lead mapping for each methodology
    for m in all_methodologies:
        mid = MethodologyId(m["methodology_id"])
        expected_lead = METHODOLOGY_DOMAIN_LEAD_MAP[mid]
        assert m["domain_lead"] == expected_lead
        assert "@agent:" in m["primary_agent"]

    # Filter by category
    foundation = orchestrator.list_methodologies(MethodologyCategory.FOUNDATION)
    assert len(foundation) == 6
    dev = orchestrator.list_methodologies(MethodologyCategory.DEVELOPMENT)
    assert len(dev) == 5
    quality = orchestrator.list_methodologies(MethodologyCategory.QUALITY)
    assert len(quality) == 6
    ops = orchestrator.list_methodologies(MethodologyCategory.OPERATIONS)
    assert len(ops) == 3


def test_orchestrator_get_methodology_contract():
    """Verify contract retrieval by enum and string with domain lead metadata."""
    orchestrator = UniversalMasterOrchestrator()
    
    # Contract by enum
    contract_db = orchestrator.get_methodology_contract(MethodologyId.DATABASE_DESIGN)
    assert contract_db is not None
    assert contract_db["methodology_id"] == "DATABASE_DESIGN"
    assert contract_db["category"] == "FOUNDATION"
    assert contract_db["domain_lead"] == "lead-database"

    # Contract by string
    contract_sec = orchestrator.get_methodology_contract("security_audit")
    assert contract_sec is not None
    assert contract_sec["methodology_id"] == "SECURITY_AUDIT"
    assert contract_sec["domain_lead"] == "lead-security"


def test_orchestrator_execute_single_methodology_with_cross_verification():
    """Verify executing an individual methodology and peer cross-verification."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        orchestrator = UniversalMasterOrchestrator(workspace_root=root)

        result = orchestrator.execute_methodology(
            MethodologyId.PRD_CREATION,
            project_name="E-Commerce SuperApp",
            verifier_agent_id="lead-architecture",
        )

        assert result.success
        assert (root / "docs" / "PRD.md").is_file() or (root / "PRD.md").is_file()
        assert any("Cross-verified by lead-architecture" in ev for ev in result.evidence)


def test_orchestrator_execute_methodology_pipeline():
    """Verify executing a staged multi-phase methodology pipeline."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        orchestrator = UniversalMasterOrchestrator(workspace_root=root)

        phases = [
            MethodologyId.PRD_CREATION,
            MethodologyId.DESIGN_SPEC,
            MethodologyId.ARCHITECTURE_DESIGN,
            MethodologyId.DATABASE_DESIGN,
            MethodologyId.API_SPEC,
            MethodologyId.AGENTS_SPEC,
        ]

        report = orchestrator.execute_methodology_pipeline(
            phases=phases,
            project_name="Fintech Cloud Platform",
            parameters={"target": "aws", "auth": "oauth2"},
        )

        assert report["status"] == "PIPELINE_COMPLETED"
        assert report["success"] is True
        assert report["total_phases_requested"] == 6
        assert report["phases_executed_count"] == 6
        assert len(report["executed_phases"]) == 6

        # Check all canonical documentation files were generated in docs/ (or root)
        expected_files = ["PRD.md", "TRD.md", "DESIGN.md", "ARCHITECTURE.md", "DATABASE.md", "API.md", "AGENTS.md"]
        for fname in expected_files:
            assert (root / "docs" / fname).is_file() or (root / fname).is_file()
