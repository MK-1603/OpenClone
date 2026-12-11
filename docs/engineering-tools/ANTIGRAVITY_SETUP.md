# Google Antigravity IDE Setup Guide

**Tool ID:** `tool-antigravity` · **Verified Version:** `1.5.20` · **Integration Status:** `OPERATIONAL`

Google Antigravity serves as OpenClone's host multi-agent IDE, running OpenClone's 49-tool stdio MCP server alongside Antigravity plugins, user rules, and skills.

## 1. Global vs Workspace Boundaries

- **Global User Configuration** *(never overwritten by OpenClone)*:
  - `~/.gemini/antigravity/mcp_config.json` (global MCP registrations)
  - `~/.gemini/config/plugins/` (installed plugins: `coderabbit`, `ralph-loop`, `conductor`, `mobbin`, `chrome-devtools-plugin`, `openclone`)
  - `~/.gemini/config/skills/` (shared skills: `gsd-*`, `ponytail-*`, `playwright-cli`)
- **Workspace Configuration** *(versioned safely with no secrets)*:
  - `.agent/` / `.gemini/` workspace rules and workflows
  - Project `AGENTS.md`, `PROJECT.md`, and `conductor/` SDD track files

## 2. Registering OpenClone MCP in Antigravity

Add OpenClone to your workspace or user MCP config without storing credentials:

```json
{
  "mcpServers": {
    "openclone": {
      "command": "python",
      "args": ["-m", "openclone.mcp"],
      "cwd": "${workspaceFolder}"
    }
  }
}
```

## 3. Verifying Active Plugins & MCPs

Use Antigravity Plugins Manager or CLI (`agy plugin list --json`, `agy mcp list`) on the host machine to verify plugin versions and sign-in status. Unauthenticated or paid-tier plugins must remain marked `DEGRADED` in `IntegrationRegistry` until verified.
