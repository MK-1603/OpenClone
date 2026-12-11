# OpenClone Command Reference (v1.0.0)

OpenClone registers **144 commands** across 14 command groups in `src/openclone/terminal/command_registry.py`.
For the complete end-to-end workflow and MCP tools, see [USER_GUIDE.md](../../USER_GUIDE.md).

## Command Groups
1. `core` — Session, help, diagnostics (`doctor`, `status`, `setup`, `version`)
2. `workspace` — Project discovery, inspection (`inspect`, `reverse-analyze`)
3. `engineering` — Engineering domains, specialists, capabilities (`capabilities verify`)
4. `ai` — AI providers, model routing, prompts, agents (`providers list`, `agents list`)
5. `design` — Design systems, tokens, accessibility, UI/UX audit
6. `database` — Database providers, schemas, migrations, backups
7. `security` — Authentication, RBAC, secret scanning, security audit
8. `integrations` — MCP servers, plugins, external account connections
9. `infrastructure` — Storage, email, cache, background jobs
10. `git` — Git status, diff, review, commit, push, GitHub account switching
11. `deployment` — Vercel, Render, unified deployment control plane (`ship`)
12. `automation` — Engineering workflows and managed local runtime
13. `distribution` — Windows executable, installer, and release packaging
14. `documentation` — Logs, diagnostics reports, and documentation generation
