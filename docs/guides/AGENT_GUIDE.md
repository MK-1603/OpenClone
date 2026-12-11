# OpenClone Agent Guide (v1.0.0)

OpenClone's `AgentRegistry` (`src/openclone/intelligence/agent_registry.py`) registers **16 core specialist agents** backed by role specifications in `agents/`.

## Inspecting Agents
```powershell
openclone agents list
```

## Core Agent Roles
- `orchestrator` — Coordinates multi-step engineering execution
- `product-requirements-agent` / `product-architect-agent` — Requirements and system design
- `frontend-agent` / `ui-design-agent` / `ux-research-agent` — UI/UX & frontend engineering
- `backend-agent` / `database-agent` — APIs, data models, and migrations
- `security-agent` / `test-qa-agent` / `independent-verifier-agent` — Security, testing, and verification
- `ai-engineering-agent` / `devops-release-agent` / `documentation-agent` / `integration-agent` / `performance-reliability-agent`
