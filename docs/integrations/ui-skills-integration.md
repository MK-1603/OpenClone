# OpenClone — UI Skills Ecosystem Integration

**Official Source:** `https://www.ui-skills.com/agents/antigravity`  
**Registry:** `https://www.ui-skills.com/skills` | **MCP:** `https://www.ui-skills.com/mcp` | **CLI:** `npx ui-skills`

---

## 1. Architecture Overview

OpenClone integrates the UI Skills ecosystem additively via [`src/openclone/ui_skills/`](../../src/openclone/ui_skills/) without overwriting existing `.mcp.json` or Antigravity configurations:

- **Registry Connector (`connector.py`):** Connects to `https://www.ui-skills.com/mcp` (`list_skills`, `get_skill`) and `npx ui-skills` CLI, reporting live availability honestly when offline or sandboxed.
- **Skill Manager (`manager.py`):** Maintains 17 canonical categories (`Accessibility`, `Architecture`, `Code Quality`, `Color`, `Debugging`, `Frontend`, `Frontend Frameworks`, `Interaction`, `Motion`, `Performance`, `Design Systems`, `Testing`, `Tooling`, `Typography`, `UI`, `Video`, `3D`) plus custom OpenClone categories, and a curated 5-skill starter collection (`ui-skills-root`, `frontend-design`, `improve-ui`, `improve-react`, `improve-animations`).
- **Skill Router (`router.py`):** Routes `USER REQUEST -> INTENT -> STACK -> SKILL -> AGENT` with progressive disclosure (prefers 1 skill, max 3) mapped to existing OpenClone agents (`design-system-agent`, `ui-designer-agent`, `frontend-developer-agent`, `creative-agent`, `accessibility-agent`, `automation-testing-agent`, `code-review-agent`).
- **Antigravity Adapter (`antigravity_adapter.py`):** Installs validated skills into `.agents/skills/` (project) or `~/.gemini/config/skills/` (global) with `.agent/skills/` legacy discovery, YAML frontmatter checks, untrusted script inspection, atomic staging/recovery, and `HarnessEngine` isolation.

---

## 2. Security & Governance

- External skill instructions are loaded as non-pinned `untrusted_skill` context slices in `HarnessEngine`; user instructions and global security policies remain pinned and cannot be overridden.
- Supporting scripts containing restricted patterns (`rm -rf`, `curl `, `wget `, `Invoke-Expression`, `eval(`, `exec(`) are blocked unless explicitly approved (`approve_scripts=True`).
- Upstream revisions are recorded directly from verified metadata or marked `"unknown"` (never fabricated).
