# MCP Servers Integration Architecture

OpenClone orchestrates both its own host-neutral MCP server ([`server.py`](../../src/openclone/mcp/server.py), **49 tools**) and external ecosystem MCP servers registered inside [`ToolRegistry`](../../src/openclone/intelligence/tool_registry.py).

## Registered MCP Servers

| Tool ID | Server | Transport | Verified Capabilities | Current Status |
|---|---|---|---|---|
| `tool-openclone-mcp` | `openclone` | `stdio` JSON-RPC | 49 engineering, IIPD, ML, UI, & bridge tools | `OPERATIONAL` |
| `tool-context7` | `context7` | Hosted MCP (lazy) | `resolve-library-id`, `query-docs` | `OPERATIONAL` *(live call verified)* |
| `tool-21st-dev` | `21st` | Hosted MCP (lazy) | `search`, `get_component`, `get_theme`, `get_inspiration`, `search_logo` | `CONFIGURED` |
| `tool-shadcn-mcp` | `shadcn` | Stdio MCP (lazy) | `get_project_registries`, `search_items_in_registries`, `get_add_command_for_items` | `CONFIGURED` *(requires `components.json`)* |
| `tool-chrome-devtools-mcp` | `chrome-devtools-mcp` | Stdio Plugin (`v1.10.1`) | DOM, network, console, LCP, memory leak & a11y debugging | `CONFIGURED` |

## Connection Verification & Error Handling

1. **Pre-Flight Check:** Never assume an external service exposes an API or MCP without schema and live probe verification.
2. **Budget & Retries:** Bridges in [`adapters.py`](../../src/openclone/intelligence/integrations_bridge/adapters.py) enforce `max_retries=2`, call limits (e.g., Context7 max 3 calls/question), and graceful local fallbacks (`openclone_local_reference_fallback`, `openclone_ui_intelligence_fallback`).
3. **API Key Management:** Never place real keys in `mcp_config.json`, `plugin.json`, or repository files; rely on Antigravity's plugin OAuth manager or environment variable placeholders.
