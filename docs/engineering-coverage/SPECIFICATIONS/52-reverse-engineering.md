# 52 — Reverse Engineering

**Engineering area:** Codebase discovery, AS-IS architecture reconstruction, and brownfield intelligence  
**Maturity:** IMPLEMENTED & INTEGRATED — backed by `src/openclone/reverse_engineering/` and CLI `openclone inspect` / `openclone reverse-analyze`.

## Purpose
Inspects existing/brownfield repositories safely to reconstruct modules, dependencies, AST symbols, import graphs, call relationships, dead code candidates, duplicate blocks, database schemas/migrations, API routes, security findings, and technical debt before making edits.

## Runtime Implementation
- Engine: `src/openclone/reverse_engineering/engine.py` (`ReverseEngineeringEngine.analyze`)
- Inspectors: `src/openclone/reverse_engineering/inspectors.py` (`RepositoryInspector`, `ManifestInspector`, `AstInspector`, `DataModelInspector`, `ApiRouteInspector`, `SecurityInspector`, `ArchitectureGraphInspector`)
- Artifact Adapter: `src/openclone/reverse_engineering/rea_adapter.py` (`REAReverseEngineeringEngine`)
- CLI: `openclone inspect` and `openclone reverse-analyze`

## Execution Levels & Authorization
- `LEVEL_1_STATIC` — Read-only workspace inspection confined strictly inside `workspace_root`.
- `LEVEL_2_RUNTIME` / `LEVEL_3_DEEP` — Require explicit `human_approved=True` (`PermissionError` raised otherwise).

## Companion Test Plan
`../TEST-PLANS/52-reverse-engineering-tests.md`
