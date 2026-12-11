# Integration Changelog

- **2026-12-06 (Integration & Compatibility Upgrade v2.1):**
  - Added [`integrations_bridge`](../../src/openclone/intelligence/integrations_bridge/__init__.py) unifying CodeRabbit, Ralph Loop, Context7, Conductor, and Mobbin.
  - Added centralized `docs/engineering-tools/` 8-document suite and extended [`ToolRegistry`](../../src/openclone/intelligence/tool_registry.py) + [`IntegrationRegistry`](../../src/openclone/intelligence/integration_registry.py).
  - Expanded [`OpenCloneMCPServer`](../../src/openclone/mcp/server.py) to **49** MCP tools.
  - Resolved stale `taste-skill` paths in `agents/` & `framework/agents/` restoring full `pytest tests/` green status.
