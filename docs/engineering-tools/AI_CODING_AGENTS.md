# AI Coding Agents & Host Interoperability

OpenClone decouples engineering intelligence from any single editor so every coding agent reads the same registries, governance rules, and verification gates.

## Supported Agent Platforms

| Platform | Tool ID | Integration Mechanism | Local Status | Reference |
|---|---|---|---|---|
| **Google Antigravity IDE** | `tool-antigravity` | Native plugins, skills, rules, subagents, stdio MCP | `OPERATIONAL` | [Antigravity Setup](ANTIGRAVITY_SETUP.md) |
| **Roo Code** | `tool-roo-code` | VS Code extension consuming OpenClone stdio MCP (`.roo/mcp.json`) & `.roorules` | `DISCOVERED` *(external; not installed locally)* | [Tool Integration](TOOL_INTEGRATION.md) |
| **Claude Code / Codex / Cursor** | Host adapters | Standardized `.claude-plugin/`, `.codex-plugin/`, `.cursor/mcp.json` manifests | `CONFIGURED` | [Host Compatibility Matrix](../integrations/HOST_COMPATIBILITY_MATRIX.md) |

## Roo Code Workspace Integration Example (Non-Destructive)

```json
{
  "mcpServers": {
    "openclone": {
      "command": "python",
      "args": ["-m", "openclone.mcp"]
    }
  }
}
```

Do not overwrite existing user-level `.roo` or IDE configs automatically; require explicit human confirmation before writing workspace host configs.
