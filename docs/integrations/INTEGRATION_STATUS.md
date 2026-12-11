# Integration Status & Changelog

## Verified Status Snapshot (`2026-12-06`)

- `context7`: `OPERATIONAL` — Verified live calls to `resolve-library-id` (`/reactjs/react.dev`) and `query-docs`.
- `coderabbit`: `OPERATIONAL` — Verified plugin v1.4.0 + live `connection_status` (`authenticated: true`); bridge fallback verified in unit tests.
- `ralph-loop`: `OPERATIONAL` — Verified plugin stop hook schema + bounded loop convergence and cap enforcement tests.
- `conductor`: `OPERATIONAL` — Verified plugin v0.3.0 + track artifact generation and failure reporting tests.
- `mobbin`: `DEGRADED` — Installed v1.5.0; live `list_collections` call explicitly reported paid plan requirement -> routes cleanly to `UIIntelligenceSystem` fallback.

## Changelog (`v2.1`)
- Fixed 3 `test_agent_intelligence.py` failures caused by stale `framework/skills/taste-skill/SKILL.md` references.
- Extended `ToolRegistry` with Engineering Tools (`GSD Core`, `Antigravity`, `Roo Code`, `Ponytail`, `Chrome DevTools MCP`, `Playwright CLI`, `21st.dev`, `Context7`, `shadcn`, plus bridge tools) and 10-stage workflow matrix.
- Added `src/openclone/intelligence/integrations_bridge/` (`CodeRabbitBridge`, `RalphLoopBridge`, `Context7Bridge`, `ConductorBridge`, `MobbinBridge`, `IntegrationWorkflowOrchestrator`).
- Mounted `openclone_list_engineering_tools`, `openclone_check_antigravity_integrations`, and `openclone_orchestrate_external_workflow` on `OpenCloneMCPServer` (49 tools total).
