# OpenClone Usage — Command Reference (v1.0.0)

OpenClone registers **144 commands** across 14 groups in `src/openclone/terminal/command_registry.py`:
- **General:** `help`, `version`, `status`, `setup`, `doctor`, `dashboard`, `config`, `history`
- **AI:** `ai providers`, `ai status`, `ai models`, `ai test`, `ai default`, `ask`, `research`
- **Providers:** `chatgpt connect`, `chatgpt status`, `claude connect`, `claude status`, `openai connect`, `provider use`
- **Engineering:** `agents list`, `agents inspect`, `agents run`, `skills list`, `skills inspect`, `skills validate`, `projects list`, `projects analyze`, `workspace`
- **Integrations & Deployment:** `github connect`, `vercel connect`, `providers list`, `mcp inspect`, `vercel deploy`, `ship --dry-run`, `ship preview`, `ship production`

See [USER_GUIDE.md](../../USER_GUIDE.md) for the complete MCP and runtime workflow reference.
