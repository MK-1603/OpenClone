# OpenClone Engineering Tools & MCP Integration

This directory documents and governs the external AI development platforms, planning systems, MCP servers, browser automation tools, code quality disciplines, and engineering workflows registered inside OpenClone's centralized `ToolRegistry` ([`tool_registry.py`](../../src/openclone/intelligence/tool_registry.py)).

## Documentation Index

| Document | Focus |
|---|---|
| [Antigravity Setup](ANTIGRAVITY_SETUP.md) | Global & workspace Antigravity configuration, plugins, rules, and MCP hosting |
| [MCP Servers](MCP_SERVERS.md) | Model Context Protocol architecture, Context7, 21st.dev, shadcn, Chrome DevTools MCP |
| [AI Coding Agents](AI_CODING_AGENTS.md) | Antigravity, Roo Code, Claude Code, Codex, and conflict-free system-of-record boundaries |
| [Engineering Skills](ENGINEERING_SKILLS.md) | GSD Core, Ponytail, Conductor, Ralph Loop, Mobbin, Taste Skill, and skill portability |
| [Browser Automation](BROWSER_AUTOMATION.md) | Chrome DevTools MCP and Playwright CLI verification workflows |
| [Tool Integration](TOOL_INTEGRATION.md) | Centralized `ToolRegistry` schema, lifecycle states, and 10-stage workflow participation |
| [Security Guidelines](SECURITY_GUIDELINES.md) | Secret protection, non-cloning, least-privilege scopes, and approval gates |

## End-to-End Engineering Workflow

`Research -> Requirements -> Architecture -> Planning -> Implementation -> Documentation -> Browser Testing -> Code Review -> Validation -> Deployment`

See [Tool Integration](TOOL_INTEGRATION.md) and [Integration Architecture](../integrations/INTEGRATION_ARCHITECTURE.md) for conditional routing and stage contracts.
