# Existing OpenClone Integration Architecture

- **Master Intelligence Layer:** [`EngineeringIntelligenceCore`](../../src/openclone/intelligence/core.py) coordinates `SkillRegistry`, `ToolRegistry`, `AgentRegistry`, `IntegrationRegistry`, `UIIntelligenceSystem`, and `IntegrationWorkflowOrchestrator`.
- **Host Platform Gateway:** [`IntegrationManager`](../../src/openclone/integrations/manager.py) and [`PlatformCapabilityRegistry`](../../src/openclone/integrations/registry.py) govern IDE hosts (Antigravity, VS Code, Cursor, JetBrains, Zed, Claude Code).
- **MCP Interface:** [`OpenCloneMCPServer`](../../src/openclone/mcp/server.py) serves **49 tools**, resources, and prompts over JSON-RPC 2.0 stdio.
