"""Test suite for OpenClone Documentation Intelligence, Schemas, and Traceability."""
import json
from pathlib import Path
import pytest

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

ROOT = Path(__file__).resolve().parent.parent


def test_canonical_schemas_valid_json():
    """Verify that all 5 canonical document schemas are valid JSON."""
    schemas_dir = ROOT / "framework" / "schemas"
    expected_schemas = [
        "prd.schema.json",
        "design.schema.json",
        "architecture.schema.json",
        "database.schema.json",
        "api.schema.json",
    ]
    for s_name in expected_schemas:
        schema_path = schemas_dir / s_name
        assert schema_path.is_file(), f"Missing schema file: {s_name}"
        content = json.loads(schema_path.read_text(encoding="utf-8"))
        assert content.get("$schema") is not None
        assert content.get("title") is not None
        assert content.get("type") == "object"


def test_validator_with_valid_prd(tmp_path):
    """Test validation of a fully compliant PRD document."""
    prd_content = """# PRD: ManMadhan Store

## 1. Project Overview
- **Mission:** High-converting e-commerce platform.
- **Target Audience:** Digital shoppers.
- **Problem Statement:** Existing platforms suffer from stock discrepancies.

## 2. User Personas
- **Buyer:** Wants fast, seamless checkout.
- **Admin:** Manages catalog and fulfillment.

## 3. Functional Requirements
- **FR-001: Customer Registration** - Priority: HIGH
  - Acceptance Criteria: User can register with email and password.
- **FR-002: Product Catalog Search** - Priority: CRITICAL
  - Acceptance Criteria: User can search products by name with <100ms latency.
- **FR-003: Cart Stock Reservation** - Priority: HIGH
  - Acceptance Criteria: Reserving stock holds item for 15 minutes.

## 4. Non-Functional Requirements
- **NFR-001:** p95 latency < 120ms.
- **NFR-002:** 99.99% uptime target.
"""
    doc_path = tmp_path / "PRD.md"
    doc_path.write_text(prd_content, encoding="utf-8")

    validator = CanonicalDocumentValidator(workspace_root=tmp_path)
    res = validator.validate_file(doc_path, CanonicalDocType.PRD)

    assert res.is_valid is True
    assert len(res.errors) == 0
    assert res.extracted_metadata["functional_requirements_count"] == 3
    assert res.extracted_metadata["non_functional_requirements_count"] == 2


def test_validator_with_missing_sections(tmp_path):
    """Test validator reporting errors when mandatory sections are absent."""
    broken_prd = """# Broken PRD
Just a small summary with no structured headings.
"""
    doc_path = tmp_path / "PRD.md"
    doc_path.write_text(broken_prd, encoding="utf-8")

    validator = CanonicalDocumentValidator(workspace_root=tmp_path)
    res = validator.validate_file(doc_path, CanonicalDocType.PRD)

    assert res.is_valid is False
    assert len(res.errors) >= 3


def test_validator_design_and_architecture(tmp_path):
    """Test validation of DESIGN.md and ARCHITECTURE.md."""
    design_content = """# DESIGN SPECIFICATION

## 1. Design Tokens
Color tokens: #0A0A0B, #FAFAFA, #2563EB.

## 2. Typography
Inter and Cabinet Grotesk font hierarchy.

## 3. Spatial Grid & Layout
Based on a strict 8px baseline unit grid.

## 4. Accessibility
Complies with WCAG_2.1_AAA standards with 7:1 contrast ratios.
"""
    design_path = tmp_path / "DESIGN.md"
    design_path.write_text(design_content, encoding="utf-8")

    arch_content = """# SYSTEM ARCHITECTURE

## 1. System Topology & Architecture Pattern
Modular monolith architecture with transactional outbox.

## 2. Tech Stack
Next.js 15, FastAPI, PostgreSQL, Redis.

## 3. C4 Diagrams & Models
```mermaid
graph TD
    Client --> API
    API --> DB
```

## 4. Boundaries & ADRs
- **ADR-001: PostgreSQL with Row Locking** - Status: ACCEPTED
"""
    arch_path = tmp_path / "ARCHITECTURE.md"
    arch_path.write_text(arch_content, encoding="utf-8")

    validator = CanonicalDocumentValidator(workspace_root=tmp_path)
    design_res = validator.validate_file(design_path, CanonicalDocType.DESIGN)
    arch_res = validator.validate_file(arch_path, CanonicalDocType.ARCHITECTURE)

    assert design_res.is_valid is True
    assert design_res.extracted_metadata["taste_skill_compliant"] is True
    assert arch_res.is_valid is True
    assert arch_res.extracted_metadata["mermaid_diagrams_count"] == 1
    assert arch_res.extracted_metadata["adrs_found"] == 1


def test_requirement_tracer(tmp_path):
    """Test tracing requirements from PRD to source files and tests."""
    prd_path = tmp_path / "PRD.md"
    prd_path.write_text("""# PRD
## Functional Requirements
- **FR-001: User Auth** - Priority: HIGH
- **FR-002: Catalog Search** - Priority: MEDIUM
""", encoding="utf-8")

    # Create dummy source and test files
    src_dir = tmp_path / "src"
    src_dir.mkdir()
    (src_dir / "auth.py").write_text("# Implements FR-001\ndef login(): pass", encoding="utf-8")

    test_dir = tmp_path / "tests"
    test_dir.mkdir()
    (test_dir / "test_auth.py").write_text("def test_fr_001_login(): assert True", encoding="utf-8")

    tracer = RequirementTracer(workspace_root=tmp_path)
    report = tracer.generate_traceability_matrix(prd_path=prd_path, src_dir=src_dir, test_dir=test_dir)

    assert report["total_requirements"] == 2
    assert report["implemented_count"] == 1
    assert report["tested_count"] == 1
    assert "FR-001" not in report["unimplemented_requirements"]
    assert "FR-002" in report["unimplemented_requirements"]


def test_documentation_synchronizer_drift_detection(tmp_path):
    """Test detection of API and database drift."""
    api_path = tmp_path / "API.md"
    api_path.write_text("""# API Spec
## Endpoints
GET /api/v1/users
POST /api/v1/login
""", encoding="utf-8")

    src_dir = tmp_path / "src"
    src_dir.mkdir()
    # Code implements GET /api/v1/users AND undocumented POST /api/v1/admin/purge
    (src_dir / "routes.py").write_text("""
@app.get("/api/v1/users")
def get_users(): pass

@app.post("/api/v1/admin/purge")
def purge(): pass
""", encoding="utf-8")

    sync = DocumentationSynchronizer(workspace_root=tmp_path)
    drift_reports = sync.detect_api_drift(api_doc_path=api_path, src_dir=src_dir)

    drift_types = [d.drift_type for d in drift_reports]
    assert "UNDOCUMENTED_ROUTE" in drift_types
    undoc = next(d for d in drift_reports if d.drift_type == "UNDOCUMENTED_ROUTE")
    assert "/api/v1/admin/purge" in undoc.actual
