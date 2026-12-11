# OpenClone UI Skills Architecture, Governance & Operations Guide

Implements the centralized UI Skills integration in [`src/openclone/ui_skills/`](../../../src/openclone/ui_skills/):

1. **Registry Connector (`connector.py`):** Supports MCP (`list_skills`, `get_skill`) and `npx ui-skills` CLI (`cli_categories()`, `cli_list()`, `cli_get()`) with honest `check_health()` reporting (returns `available: false` when offline/403).
2. **Skill Manager (`manager.py`):** Tracks 17 canonical categories + custom categories, curated 5-skill collection, duplicate detection, update detection, and removal.
3. **Skill Router (`router.py`):** Routes `USER REQUEST -> INTENT -> STACK -> SKILL -> AGENT` with progressive disclosure (`1–3` max skills) mapped to existing OpenClone agents (`design-system-agent`, `ui-designer-agent`, `frontend-developer-agent`, `creative-agent`, `accessibility-agent`, `automation-testing-agent`, `code-review-agent`).
4. **Antigravity Adapter (`antigravity_adapter.py`):** Discovers `.agents/skills/` (project), `~/.gemini/config/skills/` (global), and `.agent/skills/` (legacy), validates YAML frontmatter, blocks untrusted scripts (`BLOCKED_UNTRUSTED_SCRIPT`), recovers interrupted installs, and syncs verified skills via `sync_discovered_to_registry()`.
5. **Harness & Loop Integration:** Loads external skills as non-pinned `untrusted_skill` slices in `HarnessEngine` so global security policies and user instructions cannot be overridden.

## Troubleshooting
- **`HTTP Error 403` / `npm E403`:** Sandbox blocks outbound network access to `ui-skills.com` and `registry.npmjs.org`. Run `npx ui-skills` or `UISkillsRegistryConnector` in a networked terminal, or use `sync_discovered_to_registry()` for locally installed `.agents/skills/`.
