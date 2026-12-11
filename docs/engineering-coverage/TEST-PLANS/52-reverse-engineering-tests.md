# 52 — Reverse Engineering Test Plan

## Target Implementation & Tests
- Unit & static polyglot tests: `tests/test_reverse_engineering.py`
- Level 2 runtime authorization tests: `tests/test_reverse_engineering_level2.py`
- Integrated graph, import/call edge, security pattern, and orchestrator tests: `tests/test_engineering_architecture_upgrade.py`

## Verification Cases
1. Empty repository baseline (`total_files == 0`, safe `ConfidenceLevel.MEDIUM`).
2. `LEVEL_2_RUNTIME` without `human_approved=True` raises `PermissionError`.
3. Python/JS/TS AST symbol & cyclomatic complexity extraction.
4. Import graph, function call edges, dead-code candidates, and duplicate block detection.
5. SQL DDL + SQLAlchemy/Django entity, FK, and migration discovery.
6. FastAPI/Flask/Express REST endpoint + auth detection and plaintext secret/unsafe execution checks.
