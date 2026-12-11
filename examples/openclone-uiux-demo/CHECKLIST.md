# OpenClone Demo Landing — Project Manager & Full-Stack Checklist (`landing_page`)

| ID | Phase | Category | Skill | Requirement | Verification Rule | Status |
|---|---|---|---|---|---|---|
| `PM-PLN-01` | 1. User Plan & Personas | Product Plan | `product-discovery` | Target personas, goals, pain points & KPIs documented | Personas & User Plan signed off | [ ] |
| `PM-UX-01` | 1. User Plan & Personas | User Journeys | `ux-pro` | Primary user journeys, edge cases & Given/When/Then acceptance criteria | User flows verified | [ ] |
| `PM-BRD-01` | 2. Brand, Logo & Assets | Logo System | `taste-skill` | Vector SVG logo symbol, wordmark & monochrome variants generated | openclone_validate_logo PASS | [ ] |
| `PM-AST-01` | 2. Brand, Logo & Assets | Media & Assets | `ui-ux-engineering` | Crisp SVG diagrams, favicons, OG social cards & zero broken asset links | Asset audit clean | [ ] |
| `PM-FLR-01` | 3. Floorplan & Morphism | Spatial Floorplan | `ui-ux-engineering` | 12-column spatial floorplan with symmetric gutters emitted pre-build | WireframeEngine PASS | [ ] |
| `PM-MRP-01` | 3. Floorplan & Morphism | User-Choice Theme | `design-system-engineering` | User-selectable color theme & morphism (Obsidian, Glass, Neu, Swiss, Brutal) | Semantic CSS tokens valid | [ ] |
| `PM-SLP-01` | 3. Floorplan & Morphism | Anti-Slop Gate | `taste-skill` | Zero unmotivated gradients, artificial blur blobs, or filler pills | audit-slop 0 issues | [ ] |
| `BF-FE-01` | 4. Build: Frontend | Components | `frontend-engineering` | Foundation, Navigation, Data, Feedback, Overlay & Layout components built | 6 component categories | [ ] |
| `BF-FE-02` | 4. Build: Frontend | Responsive & A11y | `accessibility-engineering` | 11-tier viewports (0 overflow), 44x44px targets, WCAG 2.2 AA contrast | Viewport & a11y pass | [ ] |
| `BF-FE-03` | 4. Build: Frontend | Motion & Type | `motion-design` | Fluid clamp() scale, tabular-nums & compositor-only reduced-motion | CSS check pass | [ ] |
| `BF-BE-01` | 5. Build: Backend | API Contracts | `api-engineering` | Type-safe endpoints, OpenAPI/RFC 7807 errors, rate limits & idempotency | API tests pass | [ ] |
| `BF-DB-01` | 6. Build: Database | Schema & Migrations | `database-engineering` | Normalized schema, indexes, zero-downtime migrations & tenant RLS | Migration & integrity check | [ ] |
| `BF-AI-01` | 7. Build: AI & Agents | Model & Guardrails | `ai-engineering` | Model routing/fallback, prompt-injection defense & context budgets | AI eval & safety pass | [ ] |
| `BF-INT-01` | 8. Build: Integrations & Security | MCP / A2A & Webhooks | `api-engineering` | MCP/A2A contracts authenticated, schema-validated & retry-safe | Integration tests pass | [ ] |
| `BF-SEC-01` | 8. Build: Integrations & Security | Security & Gate | `saas-security-baseline` | 19-point security baseline, secret redaction & human approval gate | openclone gate PASS | [ ] |
| `BF-FE-05` | 4. Build: Frontend | SEO & Conversion | `taste-skill` | Clear above-the-fold hero, single primary CTA & semantic h1->h2->h3 | SEO & hero verified | [ ] |

# OpenClone Demo Public Site — Project Manager & Full-Stack Checklist (`public_site`)

| ID | Phase | Category | Skill | Requirement | Verification Rule | Status |
|---|---|---|---|---|---|---|
| `PM-PLN-01` | 1. User Plan & Personas | Product Plan | `product-discovery` | Target personas, goals, pain points & KPIs documented | Personas & User Plan signed off | [ ] |
| `PM-UX-01` | 1. User Plan & Personas | User Journeys | `ux-pro` | Primary user journeys, edge cases & Given/When/Then acceptance criteria | User flows verified | [ ] |
| `PM-BRD-01` | 2. Brand, Logo & Assets | Logo System | `taste-skill` | Vector SVG logo symbol, wordmark & monochrome variants generated | openclone_validate_logo PASS | [ ] |
| `PM-AST-01` | 2. Brand, Logo & Assets | Media & Assets | `ui-ux-engineering` | Crisp SVG diagrams, favicons, OG social cards & zero broken asset links | Asset audit clean | [ ] |
| `PM-FLR-01` | 3. Floorplan & Morphism | Spatial Floorplan | `ui-ux-engineering` | 12-column spatial floorplan with symmetric gutters emitted pre-build | WireframeEngine PASS | [ ] |
| `PM-MRP-01` | 3. Floorplan & Morphism | User-Choice Theme | `design-system-engineering` | User-selectable color theme & morphism (Obsidian, Glass, Neu, Swiss, Brutal) | Semantic CSS tokens valid | [ ] |
| `PM-SLP-01` | 3. Floorplan & Morphism | Anti-Slop Gate | `taste-skill` | Zero unmotivated gradients, artificial blur blobs, or filler pills | audit-slop 0 issues | [ ] |
| `BF-FE-01` | 4. Build: Frontend | Components | `frontend-engineering` | Foundation, Navigation, Data, Feedback, Overlay & Layout components built | 6 component categories | [ ] |
| `BF-FE-02` | 4. Build: Frontend | Responsive & A11y | `accessibility-engineering` | 11-tier viewports (0 overflow), 44x44px targets, WCAG 2.2 AA contrast | Viewport & a11y pass | [ ] |
| `BF-FE-03` | 4. Build: Frontend | Motion & Type | `motion-design` | Fluid clamp() scale, tabular-nums & compositor-only reduced-motion | CSS check pass | [ ] |
| `BF-BE-01` | 5. Build: Backend | API Contracts | `api-engineering` | Type-safe endpoints, OpenAPI/RFC 7807 errors, rate limits & idempotency | API tests pass | [ ] |
| `BF-DB-01` | 6. Build: Database | Schema & Migrations | `database-engineering` | Normalized schema, indexes, zero-downtime migrations & tenant RLS | Migration & integrity check | [ ] |
| `BF-AI-01` | 7. Build: AI & Agents | Model & Guardrails | `ai-engineering` | Model routing/fallback, prompt-injection defense & context budgets | AI eval & safety pass | [ ] |
| `BF-INT-01` | 8. Build: Integrations & Security | MCP / A2A & Webhooks | `api-engineering` | MCP/A2A contracts authenticated, schema-validated & retry-safe | Integration tests pass | [ ] |
| `BF-SEC-01` | 8. Build: Integrations & Security | Security & Gate | `saas-security-baseline` | 19-point security baseline, secret redaction & human approval gate | openclone gate PASS | [ ] |
| `BF-FE-05` | 4. Build: Frontend | SEO & Conversion | `taste-skill` | Clear above-the-fold hero, single primary CTA & semantic h1->h2->h3 | SEO & hero verified | [ ] |

# OpenClone Demo Dashboard — Project Manager & Full-Stack Checklist (`dashboard`)

| ID | Phase | Category | Skill | Requirement | Verification Rule | Status |
|---|---|---|---|---|---|---|
| `PM-PLN-01` | 1. User Plan & Personas | Product Plan | `product-discovery` | Target personas, goals, pain points & KPIs documented | Personas & User Plan signed off | [ ] |
| `PM-UX-01` | 1. User Plan & Personas | User Journeys | `ux-pro` | Primary user journeys, edge cases & Given/When/Then acceptance criteria | User flows verified | [ ] |
| `PM-BRD-01` | 2. Brand, Logo & Assets | Logo System | `taste-skill` | Vector SVG logo symbol, wordmark & monochrome variants generated | openclone_validate_logo PASS | [ ] |
| `PM-AST-01` | 2. Brand, Logo & Assets | Media & Assets | `ui-ux-engineering` | Crisp SVG diagrams, favicons, OG social cards & zero broken asset links | Asset audit clean | [ ] |
| `PM-FLR-01` | 3. Floorplan & Morphism | Spatial Floorplan | `ui-ux-engineering` | 12-column spatial floorplan with symmetric gutters emitted pre-build | WireframeEngine PASS | [ ] |
| `PM-MRP-01` | 3. Floorplan & Morphism | User-Choice Theme | `design-system-engineering` | User-selectable color theme & morphism (Obsidian, Glass, Neu, Swiss, Brutal) | Semantic CSS tokens valid | [ ] |
| `PM-SLP-01` | 3. Floorplan & Morphism | Anti-Slop Gate | `taste-skill` | Zero unmotivated gradients, artificial blur blobs, or filler pills | audit-slop 0 issues | [ ] |
| `BF-FE-01` | 4. Build: Frontend | Components | `frontend-engineering` | Foundation, Navigation, Data, Feedback, Overlay & Layout components built | 6 component categories | [ ] |
| `BF-FE-02` | 4. Build: Frontend | Responsive & A11y | `accessibility-engineering` | 11-tier viewports (0 overflow), 44x44px targets, WCAG 2.2 AA contrast | Viewport & a11y pass | [ ] |
| `BF-FE-03` | 4. Build: Frontend | Motion & Type | `motion-design` | Fluid clamp() scale, tabular-nums & compositor-only reduced-motion | CSS check pass | [ ] |
| `BF-BE-01` | 5. Build: Backend | API Contracts | `api-engineering` | Type-safe endpoints, OpenAPI/RFC 7807 errors, rate limits & idempotency | API tests pass | [ ] |
| `BF-DB-01` | 6. Build: Database | Schema & Migrations | `database-engineering` | Normalized schema, indexes, zero-downtime migrations & tenant RLS | Migration & integrity check | [ ] |
| `BF-AI-01` | 7. Build: AI & Agents | Model & Guardrails | `ai-engineering` | Model routing/fallback, prompt-injection defense & context budgets | AI eval & safety pass | [ ] |
| `BF-INT-01` | 8. Build: Integrations & Security | MCP / A2A & Webhooks | `api-engineering` | MCP/A2A contracts authenticated, schema-validated & retry-safe | Integration tests pass | [ ] |
| `BF-SEC-01` | 8. Build: Integrations & Security | Security & Gate | `saas-security-baseline` | 19-point security baseline, secret redaction & human approval gate | openclone gate PASS | [ ] |
| `BF-FE-04` | 4. Build: Frontend | 15 App States | `frontend-engineering` | INITIAL, LOADING, EMPTY, ERROR, SUCCESS & auth states implemented | State machine verified | [ ] |
