"""Foundation Methodologies (1–6): PRD, Design, Architecture, Database, API, Agents."""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.openclone.engineering.docs.models import CanonicalDocType
from src.openclone.engineering.docs.validator import CanonicalDocumentValidator
from src.openclone.engineering.methodology.models import (
    BaseMethodology,
    MethodologyCategory,
    MethodologyContext,
    MethodologyId,
    MethodologyResult,
)

logger = logging.getLogger("openclone.engineering.methodology.foundation")


class PRDCreationMethodology(BaseMethodology):
    """Methodology 1: PRD Creation."""

    @property
    def methodology_id(self) -> MethodologyId:
        return MethodologyId.PRD_CREATION

    @property
    def category(self) -> MethodologyCategory:
        return MethodologyCategory.FOUNDATION

    @property
    def primary_agent(self) -> str:
        return "@agent:product-requirements"

    @property
    def description(self) -> str:
        return "Transform product vision into an unambiguous, scope-bounded PRD.md with FRs, NFRs, and personas."

    def execute(self, context: MethodologyContext) -> MethodologyResult:
        prd_file = context.existing_documents.get("PRD.md", context.workspace_root / "PRD.md")
        validator = CanonicalDocumentValidator(context.workspace_root)
        
        # If PRD already exists, validate it
        if prd_file.is_file():
            val_res = validator.validate_file(prd_file, CanonicalDocType.PRD)
            return MethodologyResult(
                methodology_id=self.methodology_id,
                category=self.category,
                success=val_res.is_valid,
                status="VERIFIED_EXISTING" if val_res.is_valid else "VALIDATION_FAILED",
                summary=f"Validated existing PRD.md ({val_res.extracted_metadata.get('functional_requirements_count', 0)} FRs found).",
                generated_files=[prd_file],
                artifacts={"validation": val_res.to_dict(), "metadata": val_res.extracted_metadata},
                metrics={"fr_count": val_res.extracted_metadata.get("functional_requirements_count", 0)},
                evidence=[f"PRD located at {prd_file}", f"Validation is_valid={val_res.is_valid}"],
                errors=val_res.errors,
                warnings=val_res.warnings,
                next_recommended_phases=[MethodologyId.DESIGN_SPEC, MethodologyId.ARCHITECTURE_DESIGN],
            )

        # Generate standard template PRD
        name = context.project_name or "Project"
        desc = context.description or "Enterprise software application."
        template = f"""# PRD: {name}

## 1. Project Overview
- **Mission:** {desc}
- **Target Audience:** Enterprise users, operators, and developers.
- **Problem Statement:** Operational inefficiencies and manual overhead.

## 2. User Personas
- **Primary Operator:** Needs fast, resilient execution with complete visibility.
- **Administrator:** Governs permissions, auditing, and platform security.

## 3. Functional Requirements
- **FR-001: Core System Initialization** - Priority: CRITICAL
  - Acceptance Criteria: System initializes workspace cleanly and verifies dependencies.
- **FR-002: Secure Entity Management** - Priority: HIGH
  - Acceptance Criteria: Users can create and manage records with optimistic locking.
- **FR-003: Operational State Reporting** - Priority: MEDIUM
  - Acceptance Criteria: Dashboard exposes real-time status and error metrics.

## 4. Non-Functional Requirements
- **NFR-001:** p95 API response latency < 150ms.
- **NFR-002:** 99.99% availability with zero data loss during failover.
"""
        prd_file.write_text(template, encoding="utf-8")
        val_res = validator.validate_file(prd_file, CanonicalDocType.PRD)

        return MethodologyResult(
            methodology_id=self.methodology_id,
            category=self.category,
            success=val_res.is_valid,
            status="GENERATED",
            summary=f"Generated canonical PRD.md for {name} with 3 baseline FRs.",
            generated_files=[prd_file],
            artifacts={"metadata": val_res.extracted_metadata},
            metrics={"fr_count": 3},
            evidence=[f"Generated PRD at {prd_file}"],
            next_recommended_phases=[MethodologyId.DESIGN_SPEC, MethodologyId.ARCHITECTURE_DESIGN],
        )


class DesignSpecMethodology(BaseMethodology):
    """Methodology 2: DESIGN.md Specification (Taste Skill v2.6.0 Anti-Slop)."""

    @property
    def methodology_id(self) -> MethodologyId:
        return MethodologyId.DESIGN_SPEC

    @property
    def category(self) -> MethodologyCategory:
        return MethodologyCategory.FOUNDATION

    @property
    def primary_agent(self) -> str:
        return "@agent:ui-design-agent"

    @property
    def description(self) -> str:
        return "Establish visual identity, design tokens, typography, 8pt spatial grid, and WCAG accessibility."

    def execute(self, context: MethodologyContext) -> MethodologyResult:
        doc_file = context.existing_documents.get("DESIGN.md", context.workspace_root / "DESIGN.md")
        validator = CanonicalDocumentValidator(context.workspace_root)

        if doc_file.is_file():
            val_res = validator.validate_file(doc_file, CanonicalDocType.DESIGN)
            return MethodologyResult(
                methodology_id=self.methodology_id,
                category=self.category,
                success=val_res.is_valid,
                status="VERIFIED_EXISTING" if val_res.is_valid else "VALIDATION_FAILED",
                summary="Validated existing DESIGN.md.",
                generated_files=[doc_file],
                artifacts={"validation": val_res.to_dict()},
                metrics={"taste_skill_compliant": val_res.extracted_metadata.get("taste_skill_compliant", False)},
                evidence=[f"DESIGN.md validated at {doc_file}"],
                errors=val_res.errors,
                warnings=val_res.warnings,
                next_recommended_phases=[MethodologyId.ARCHITECTURE_DESIGN],
            )

        name = context.project_name or "Project"
        template = f"""# DESIGN SPECIFICATION: {name}

## 1. Design Tokens
- **Surface & Background:** `#0A0A0B` (Root Dark), `#18181B` (Card/Surface)
- **Text:** `#FAFAFA` (Primary Text), `#A1A1AA` (Muted/Secondary)
- **Accent:** `#2563EB` (Primary Action Token, reserved for primary CTA)
- **Border:** `#27272A` (Subtle 1px divider)

## 2. Typography
- **Font Sans:** Inter, -apple-system, BlinkMacSystemFont, sans-serif
- **Scale:**
  - Heading 1: 32px / 36px line-height, semi-bold
  - Heading 2: 24px / 28px line-height, semi-bold
  - Body: 15px / 22px line-height, regular
  - Caption: 12px / 16px line-height, medium

## 3. Spatial Grid & Layout
- **Baseline Unit:** Strict 8px spatial grid (8px, 16px, 24px, 32px, 48px, 64px).
- **Layout Principle:** Single-section focus, high information density, zero floating cards without purpose.

## 4. Accessibility
- **Standard:** WCAG_2.1_AAA compliance.
- **Contrast Ratios:** Minimum 7:1 for normal body text; 4.5:1 for large display headers.
"""
        doc_file.write_text(template, encoding="utf-8")
        val_res = validator.validate_file(doc_file, CanonicalDocType.DESIGN)

        return MethodologyResult(
            methodology_id=self.methodology_id,
            category=self.category,
            success=val_res.is_valid,
            status="GENERATED",
            summary=f"Generated Taste Skill v2.6.0 DESIGN.md for {name}.",
            generated_files=[doc_file],
            artifacts={"metadata": val_res.extracted_metadata},
            metrics={"baseline_unit": 8, "wcag": "AAA"},
            evidence=[f"Generated DESIGN.md at {doc_file}"],
            next_recommended_phases=[MethodologyId.ARCHITECTURE_DESIGN],
        )


class ArchitectureDesignMethodology(BaseMethodology):
    """Methodology 3: ARCHITECTURE.md System Design."""

    @property
    def methodology_id(self) -> MethodologyId:
        return MethodologyId.ARCHITECTURE_DESIGN

    @property
    def category(self) -> MethodologyCategory:
        return MethodologyCategory.FOUNDATION

    @property
    def primary_agent(self) -> str:
        return "@agent:product-architect"

    @property
    def description(self) -> str:
        return "Define system boundaries, C4 models, tech stack justification, and ADRs."

    def execute(self, context: MethodologyContext) -> MethodologyResult:
        doc_file = context.existing_documents.get("ARCHITECTURE.md", context.workspace_root / "ARCHITECTURE.md")
        validator = CanonicalDocumentValidator(context.workspace_root)

        if doc_file.is_file():
            val_res = validator.validate_file(doc_file, CanonicalDocType.ARCHITECTURE)
            return MethodologyResult(
                methodology_id=self.methodology_id,
                category=self.category,
                success=val_res.is_valid,
                status="VERIFIED_EXISTING" if val_res.is_valid else "VALIDATION_FAILED",
                summary="Validated existing ARCHITECTURE.md.",
                generated_files=[doc_file],
                artifacts={"validation": val_res.to_dict()},
                metrics={"adrs_count": val_res.extracted_metadata.get("adrs_found", 0)},
                evidence=[f"ARCHITECTURE.md validated at {doc_file}"],
                errors=val_res.errors,
                warnings=val_res.warnings,
                next_recommended_phases=[MethodologyId.DATABASE_DESIGN, MethodologyId.API_SPEC],
            )

        name = context.project_name or "Project"
        template = f"""# SYSTEM ARCHITECTURE: {name}

## 1. System Topology & Architecture Pattern
- **Pattern:** Modular Monolith with Transactional Outbox pattern.
- **Topology:** Decoupled frontend presentation layer communicating over type-safe HTTP/JSON APIs with a resilient backend service and relational persistence.

## 2. Tech Stack
- **Frontend:** Modern Web UI (Next.js / Vite React) + Tailwind CSS + Taste Skill v2.6.0 tokens
- **Backend:** Transactional API Service (Node.js / Python FastAPI)
- **Database:** PostgreSQL 16+ Primary (Relational 3NF with ACID guarantees)
- **Caching & Locks:** Redis Cluster 7.x (Distributed mutex & session store)

## 3. C4 Diagrams & Models
```mermaid
graph TD
    Client["Client App (Web / Mobile)"] --> Gateway["API Gateway / Reverse Proxy"]
    Gateway --> CoreAPI["Core Business API Service"]
    CoreAPI --> DB[("PostgreSQL 16 Primary")]
    CoreAPI --> Cache[("Redis Cluster")]
```

## 4. Boundaries & ADRs
- **ADR-001: PostgreSQL Relational Persistence** - Status: ACCEPTED
  - *Decision:* Utilize PostgreSQL for ACID transactional integrity and relational constraint enforcement.
  - *Consequences:* Guarantees zero orphaned records; requires schema migrations for structure changes.
"""
        doc_file.write_text(template, encoding="utf-8")
        val_res = validator.validate_file(doc_file, CanonicalDocType.ARCHITECTURE)

        return MethodologyResult(
            methodology_id=self.methodology_id,
            category=self.category,
            success=val_res.is_valid,
            status="GENERATED",
            summary=f"Generated ARCHITECTURE.md for {name} with C4 Mermaid models.",
            generated_files=[doc_file],
            artifacts={"metadata": val_res.extracted_metadata},
            metrics={"mermaid_diagrams": 1, "adrs": 1},
            evidence=[f"Generated ARCHITECTURE.md at {doc_file}"],
            next_recommended_phases=[MethodologyId.DATABASE_DESIGN, MethodologyId.API_SPEC],
        )


class DatabaseDesignMethodology(BaseMethodology):
    """Methodology 4: DATABASE.md Specification."""

    @property
    def methodology_id(self) -> MethodologyId:
        return MethodologyId.DATABASE_DESIGN

    @property
    def category(self) -> MethodologyCategory:
        return MethodologyCategory.FOUNDATION

    @property
    def primary_agent(self) -> str:
        return "@agent:database-agent"

    @property
    def description(self) -> str:
        return "Design relational 3NF schema, composite B-tree indexes, foreign keys, and migration strategies."

    def execute(self, context: MethodologyContext) -> MethodologyResult:
        doc_file = context.existing_documents.get("DATABASE.md", context.workspace_root / "DATABASE.md")
        validator = CanonicalDocumentValidator(context.workspace_root)

        if doc_file.is_file():
            val_res = validator.validate_file(doc_file, CanonicalDocType.DATABASE)
            return MethodologyResult(
                methodology_id=self.methodology_id,
                category=self.category,
                success=val_res.is_valid,
                status="VERIFIED_EXISTING" if val_res.is_valid else "VALIDATION_FAILED",
                summary="Validated existing DATABASE.md.",
                generated_files=[doc_file],
                artifacts={"validation": val_res.to_dict()},
                metrics={"tables_count": len(val_res.extracted_metadata.get("tables_defined", []))},
                evidence=[f"DATABASE.md validated at {doc_file}"],
                errors=val_res.errors,
                warnings=val_res.warnings,
                next_recommended_phases=[MethodologyId.API_SPEC, MethodologyId.AGENTS_SPEC],
            )

        name = context.project_name or "Project"
        template = f"""# DATABASE SPECIFICATION: {name}

## 1. Database Engine & Entities
- **Engine:** PostgreSQL 16+ Primary
- **Isolation Level:** Read Committed (Repeatable Read for Financial Transactions)

## 2. Schema & Tables
```sql
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL DEFAULT 'CUSTOMER',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    sku VARCHAR(64) NOT NULL UNIQUE,
    title VARCHAR(255) NOT NULL,
    price_cents BIGINT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

## 3. Indexes & Constraints
```sql
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_items_sku ON items(sku);
```
"""
        doc_file.write_text(template, encoding="utf-8")
        val_res = validator.validate_file(doc_file, CanonicalDocType.DATABASE)

        return MethodologyResult(
            methodology_id=self.methodology_id,
            category=self.category,
            success=val_res.is_valid,
            status="GENERATED",
            summary=f"Generated DATABASE.md for {name} with DDL and indexes.",
            generated_files=[doc_file],
            artifacts={"metadata": val_res.extracted_metadata},
            metrics={"tables": 2, "indexes": 2},
            evidence=[f"Generated DATABASE.md at {doc_file}"],
            next_recommended_phases=[MethodologyId.API_SPEC, MethodologyId.AGENTS_SPEC],
        )


class ApiSpecMethodology(BaseMethodology):
    """Methodology 5: API.md Contract Specification."""

    @property
    def methodology_id(self) -> MethodologyId:
        return MethodologyId.API_SPEC

    @property
    def category(self) -> MethodologyCategory:
        return MethodologyCategory.FOUNDATION

    @property
    def primary_agent(self) -> str:
        return "@agent:backend-agent"

    @property
    def description(self) -> str:
        return "Establish contract-first API endpoints, schemas, authentication guards, and error taxonomy."

    def execute(self, context: MethodologyContext) -> MethodologyResult:
        doc_file = context.existing_documents.get("API.md", context.workspace_root / "API.md")
        validator = CanonicalDocumentValidator(context.workspace_root)

        if doc_file.is_file():
            val_res = validator.validate_file(doc_file, CanonicalDocType.API)
            return MethodologyResult(
                methodology_id=self.methodology_id,
                category=self.category,
                success=val_res.is_valid,
                status="VERIFIED_EXISTING" if val_res.is_valid else "VALIDATION_FAILED",
                summary="Validated existing API.md.",
                generated_files=[doc_file],
                artifacts={"validation": val_res.to_dict()},
                metrics={"endpoints_count": val_res.extracted_metadata.get("endpoints_count", 0)},
                evidence=[f"API.md validated at {doc_file}"],
                errors=val_res.errors,
                warnings=val_res.warnings,
                next_recommended_phases=[MethodologyId.AGENTS_SPEC, MethodologyId.IMPLEMENTATION_PLANNING],
            )

        name = context.project_name or "Project"
        template = f"""# API SPECIFICATION: {name}

## 1. API Overview & Authentication
- **Base URL:** `/api/v1`
- **Auth Scheme:** Bearer JWT in HttpOnly SameSite=Strict cookies.

## 2. Endpoints
### Core Operations
- `GET /api/v1/health` - System health probe. Returns HTTP 200.
- `POST /api/v1/auth/register` - Create new user account.
- `POST /api/v1/auth/login` - Authenticate credentials and emit session cookie.
- `GET /api/v1/items` - List catalog items with pagination.

## 3. Error Codes & Taxonomy
- `400 BAD_REQUEST`: Malformed request body or schema validation failure.
- `401 UNAUTHORIZED`: Missing or expired authentication token.
- `403 FORBIDDEN`: Insufficient RBAC role permissions.
- `404 NOT_FOUND`: Target resource does not exist.
- `409 CONFLICT`: Duplicate entity or optimistic lock collision.
- `500 INTERNAL_ERROR`: Unhandled server exception with redacted diagnostic ID.
"""
        doc_file.write_text(template, encoding="utf-8")
        val_res = validator.validate_file(doc_file, CanonicalDocType.API)

        return MethodologyResult(
            methodology_id=self.methodology_id,
            category=self.category,
            success=val_res.is_valid,
            status="GENERATED",
            summary=f"Generated API.md for {name} with route contracts.",
            generated_files=[doc_file],
            artifacts={"metadata": val_res.extracted_metadata},
            metrics={"endpoints": 4, "error_codes": 6},
            evidence=[f"Generated API.md at {doc_file}"],
            next_recommended_phases=[MethodologyId.AGENTS_SPEC, MethodologyId.IMPLEMENTATION_PLANNING],
        )


class AgentsSpecMethodology(BaseMethodology):
    """Methodology 6: AGENTS.md Governance Specification."""

    @property
    def methodology_id(self) -> MethodologyId:
        return MethodologyId.AGENTS_SPEC

    @property
    def category(self) -> MethodologyCategory:
        return MethodologyCategory.FOUNDATION

    @property
    def primary_agent(self) -> str:
        return "@agent:orchestrator"

    @property
    def description(self) -> str:
        return "Define multi-agent workforce contracts, tool access limits, and human approval gates."

    def execute(self, context: MethodologyContext) -> MethodologyResult:
        doc_file = context.existing_documents.get("AGENTS.md", context.workspace_root / "AGENTS.md")
        validator = CanonicalDocumentValidator(context.workspace_root)

        if doc_file.is_file():
            val_res = validator.validate_file(doc_file, CanonicalDocType.AGENTS)
            return MethodologyResult(
                methodology_id=self.methodology_id,
                category=self.category,
                success=val_res.is_valid,
                status="VERIFIED_EXISTING" if val_res.is_valid else "VALIDATION_FAILED",
                summary="Validated existing AGENTS.md.",
                generated_files=[doc_file],
                artifacts={"validation": val_res.to_dict()},
                metrics={"agents_count": len(val_res.extracted_metadata.get("agents_declared", []))},
                evidence=[f"AGENTS.md validated at {doc_file}"],
                errors=val_res.errors,
                warnings=val_res.warnings,
                next_recommended_phases=[MethodologyId.IMPLEMENTATION_PLANNING],
            )

        name = context.project_name or "Project"
        template = f"""# AGENTS SPECIFICATION: {name}

## 1. Agent Roster
- `@agent:orchestrator` — Coordinates workforce, schedules topological DAG, verifies gate transitions.
- `@agent:product-architect` — Owns system design, C4 diagrams, and architectural integrity.
- `@agent:backend-engineer` — Implements APIs, domain logic, and integrations.
- `@agent:database-engineer` — Owns persistence schemas, migrations, and concurrency locks.
- `@agent:security-engineer` — Enforces zero secret leaks, WAF protection, and 19-point SaaS security baseline.
- `@agent:test-qa` — Executes automated test suites and verifies 100% pass rates.
- `@agent:independent-verifier` — Notarizes cryptographic audit ledger entries.

## 2. Permissions and Boundaries
- **No Self-Approval:** Agents cannot approve their own proposed changes.
- **Phase 0 Hard Lock:** Zero code generation permitted prior to human architectural sign-off.
- **Multi-Pass Redaction:** Secrets are automatically stripped before log persistence.
"""
        doc_file.write_text(template, encoding="utf-8")
        val_res = validator.validate_file(doc_file, CanonicalDocType.AGENTS)

        return MethodologyResult(
            methodology_id=self.methodology_id,
            category=self.category,
            success=val_res.is_valid,
            status="GENERATED",
            summary=f"Generated AGENTS.md for {name} with 7 specialist roles.",
            generated_files=[doc_file],
            artifacts={"metadata": val_res.extracted_metadata},
            metrics={"agents": 7},
            evidence=[f"Generated AGENTS.md at {doc_file}"],
            next_recommended_phases=[MethodologyId.IMPLEMENTATION_PLANNING],
        )
