# Installing OpenClone (`docs/INSTALL.md`)

OpenClone operates through a unified Python MCP server (`python -m src.openclone.mcp.server`) and native AI host plugin/rule adapters (`adapters/`, `.mcp.json`, `plugin.json`).

## Quick Setup (MCP + Host Adapters)

1. **Install Python Dependencies (Python 3.10+):**
   ```bash
   pip install -e ".[dev]"
   ```
2. **Generate / Verify Host Adapters:**
   ```bash
   python tools/build_adapters.py
   python tools/check_adapters.py
   ```
3. **Connect the Unified MCP Server:**
   Configure your AI host to launch:
   ```bash
   python -m src.openclone.mcp.server
   ```
   (Defined in `.mcp.json` at the repository root.)

## Per-Host Integration

- **Claude Code / Claude Desktop:**
  1. Register MCP: `claude mcp add openclone python -m src.openclone.mcp.server`
  2. `CLAUDE.md`, `.claude-plugin/`, and `.claude/skills/uiux-engineering/SKILL.md` load automatically.
  3. Use MCP tools (`audit_page`, `openclone_validate_project`, `openclone_run_workflow`) during implementation.
- **Google Antigravity:**
  1. Install plugin: `agy plugin install https://github.com/MK-1603/OpenClone` (uses `plugin.json` and `adapters/antigravity/`).
- **Cursor / Windsurf / GitHub Copilot / Codex / Gemini CLI / Cline / Continue / Zed:**
  1. Generated host rules live in `.cursor/rules/uiux.mdc`, `.windsurf/rules/uiux.md`, `.github/copilot-instructions.md`, `.codex-plugin/`, `GEMINI.md`, and `adapters/`.
  2. Connect `.mcp.json` or copy the host config from `adapters/<host>/`.
- **ChatGPT (Custom GPT / MCP):**
  1. Use `adapters/chatgpt/openapi.json` and `adapters/chatgpt/ai-plugin.json`.
  2. In chat-only environments without shell execution, output the verification checklist and state `Automated audit was NOT executed.`
