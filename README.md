<div align="center">

<a href="https://github.com/MK-1603/OpenClone">
  <img src="assets/branding/openclone-logo.png" alt="OpenClone 1.0.0 — Universal AI Software Engineering Framework" width="820" />
</a>

# OPENCLONE 1.0.0

**Universal AI Software Engineering Framework, Unified MCP Server & Multi-Host Plugin Ecosystem**  
*Build with Any AI. Governed by One Engineering Standard.*

[User Guide](USER_GUIDE.md) · [Documentation Index](docs/README.md) · [Project Specification](PROJECT.md) · [Host Compatibility](adapters/COMPATIBILITY.md) · [Security Policy](SECURITY.md)

</div>

---

## 1. Introduction

**OpenClone 1.0.0** (governed by the **AISDF** standard) is an open-source, deterministic AI software engineering framework, unified Model Context Protocol (MCP) server, and multi-host plugin ecosystem. It unifies requirements engineering, architecture design, specialist agent coordination, UI/UX design governance, security baselines, and release gating behind a zero-dependency Python 3.10+ standard-library core (`src/openclone/`).

---

## 2. Vision

A single, vendor-neutral engineering governance layer that any AI coding IDE or conversational model can attach to—ensuring consistent architecture, verified UI/UX quality, and auditable delivery across every host.

---

## 3. Mission

Replace ad-hoc, unverified AI code generation with deterministic task graphs, digest-bound human approvals, machine-readable UI/UX and security gates, and an immutable hash-chained audit ledger.

---

## 4. Engineering Philosophy

- **LLMs Propose; Deterministic Code & Humans Decide:** AI agents draft plans, code, and audits; deterministic validators, schemas, and human approvals gate state transitions.
- **Zero-Dependency Core:** Core runtime (`pyproject.toml`, `dependencies = []`) runs on Python 3.10+ standard library alone.
- **Truthful Maturity & Anti-AI-Slop:** Never claim a feature is tested or verified without recorded execution evidence; never emit generic UI filler, unmotivated gradients, or accessibility regressions.

---

## 5. What OpenClone Is / Is Not

| OpenClone **IS** | OpenClone **IS NOT** |
|---|---|
| A unified STDIO + Streamable HTTP MCP server (`src.openclone.mcp.server`) | A standalone GUI desktop terminal or bundled `.exe` installer |
| A deterministic local control plane (SQLite hash-chained ledger, SHA-256 plan digests, release gates) | A hosted SaaS cloud platform or autonomous remote execution sandbox |
| A multi-host adapter, skill, rule, and agent specification ecosystem (`adapters/`, `skills/`, `agents/`, `core/`) | A replacement for external security scanners (Trivy, Semgrep, TruffleHog are invoked externally) |

---

## 6. Key Capabilities

- **Unified MCP Server (`src/openclone/mcp/server.py`):** **55** default MCP tools (**49** core engineering/governance tools + **6** UI/UX & website quality tools), plus **30** additional `canonical_registry` tools when enabled, over both **STDIO** and **Streamable HTTP** (`--http`).
- **Framework Specifications (`framework/`):** **31** numbered engineering domains (`00-GOVERNANCE` to `30-AGENT-RULES-AND-VERIFICATION`), **56** execution engines (`E-001`..`E-056`), **15** workflows (`WF-001`..`WF-015`), and **27** JSON Schema Draft 2020-12 schemas.
- **Workforce & Departments (`workforce/`, `agents/`, `skills/`):** **12** specialist teams, **20** engineering departments, **73** worker definitions, **3** worker contracts, and **96** skill documents.
- **UI/UX Governance & Failure Catalog (`core/`, `tokens/`, `catalog/`):** W3C DTCG design tokens (`tokens/tokens.dtcg.json` -> `tokens/tokens.css`), **25+** static UI/UX auditors, and a **22-rule** machine-readable UI failure catalog (`catalog/errors.json`).
- **Deterministic Ledger & Release Gate:** Hash-chained SQLite audit ledger, SHA-256 digest-bound human approvals, and pinned security tool registry (`security/scanners.lock.json`).

---

## 7. Architecture Overview

```text
+-----------------------------------------------------------------------+
|                    AI Hosts & Coding IDEs                             |
|  Antigravity | Claude Code | Codex | Cursor | Windsurf | ChatGPT/Web  |
+---------------------------+-----------------------+-------------------+
                            | MCP (STDIO / HTTP)    | Native Adapters
                            v                       v
+-----------------------------------+   +-------------------------------+
| Unified MCP Server                |   | Host Plugins & Rules          |
| python -m src.openclone.mcp.server|   | adapters/, plugin.json,       |
| (55 tools: 49 core + 6 UI/UX)     |   | .mcp.json, CLAUDE.md, GEMINI  |
+---------------------------+-------+   +-------------------------------+
                            |
                            v
+-----------------------------------------------------------------------+
|                OpenClone Python 3.10+ Stdlib Core (src/openclone/)    |
|  Workforce & Departments | Intelligence & Prompts | UI/UX Auditors    |
|  Runtime State Machine   | Security & Redaction   | Resource Resolver |
+-----------------------------------------------------------------------+
                            |
                            v
+-----------------------------------------------------------------------+
|                Canonical Specifications & Registries                  |
|  framework/ (31 domains, 56 engines, 15 workflows, 27 schemas)        |
|  workforce/ (73 workers, 12 teams) | skills/ | agents/ | rules/       |
+-----------------------------------------------------------------------+
```

---

## 8. 12 Engineering Teams & 20 Departments

OpenClone organizes **73** specialist worker definitions across **12** canonical teams (`workforce/registry/teams.json`) and **20** department registries (`src/openclone/workforce/departments.py`):

- **12 Teams:** `product`, `ux-design`, `architecture`, `frontend`, `mobile`, `backend`, `data-database`, `ai-ml-agents`, `security`, `quality`, `platform-operations`, `specialized`.
- **20 Departments:** Map directly to canonical `skills/<id>/SKILL.md` and `agents/<id>.md` definitions with 0 unresolved references.

---

## 9. Engineering Intelligence System

Located in `src/openclone/intelligence/` and `docs/intelligence/README.md`, the Engineering Intelligence System provides:
- **Project Taxonomy & Classification:** Maps projects across canonical archetypes (`registry/project-taxonomy.json`, `blueprints/`).
- **Prompt Engineering Engine:** Structured dynamic prompt composition (`framework/prompts/`).
- **Adaptive Methodology:** Supports Agile, Scrum, Kanban, Waterfall, Iterative, Incremental, Spiral, DevOps, and Continuous Delivery (`src/openclone/engineering/mk_framework.py`).

---

## 10. Skills Architecture

Modular, tool-agnostic engineering playbooks live in `skills/` (96 `.md` files), including:
- Core lifecycle skills (`ui-ux-engineering`, `frontend-engineering`, `backend-engineering`, `database-engineering`, `ai-engineering`, `api-engineering`, `architecture-design`, `secure-engineering`, `testing-verification`).
- Specialized UI/UX & audit suites (`skills/taste-skill/`, `skills/uiux-audit/`, `skills/ui-ux-mistake-debugger/`).
- Deterministic UI/UX SSoT modules in `core/` (`00-principles.md` through `10-audit-schema.md`) compiled into host rules by `tools/build_adapters.py`.

---

## 11. Agent Architecture

Role contracts and domain specifications live in `agents/` (26 `.md` files) and `workforce/contracts/` (3 contracts). Core roles include `orchestrator`, `product-requirements-agent`, `product-architect-agent`, `ui-design-agent`, `ux-research-agent`, `frontend-agent`, `backend-agent`, `database-agent`, `ai-engineering-agent`, `security-agent`, `test-qa-agent`, `performance-reliability-agent`, `devops-release-agent`, `integration-agent`, `documentation-agent`, and `independent-verifier-agent`.

---

## 12. Inter-Agent Orchestration

OpenClone enforces topological execution (**Scaffold -> Frontend -> Backend -> Database -> AI/ML -> Verification**) governed by a formal finite state machine (`DRAFT -> PLANNED -> APPROVED -> READY -> RUNNING -> SUCCEEDED / FAILED`). Independent verification (`independent-verifier-agent` / EGM Goldfish pattern) ensures the author of a change never signs off on its own findings.

---

## 13. MCP Architecture (STDIO + Streamable HTTP)

OpenClone exposes one unified MCP server (`src/openclone/mcp/server.py`, `SERVER_VERSION = "1.0.0"`):
- **STDIO Transport (Default):** `python -m src.openclone.mcp.server` — configured in `.mcp.json` for local AI IDEs.
- **Streamable HTTP Transport:** `python -m src.openclone.mcp.server --http --host 127.0.0.1 --port 8765` (`src/openclone/mcp/http_transport.py`) — stdlib `ThreadingHTTPServer` supporting `POST /mcp`, `GET /health`, and `DELETE /mcp`, with strict `Origin` validation (localhost-only by default, 403 on mismatch), `OPENCLONE_MCP_TOKEN` Bearer auth via `hmac.compare_digest`, and a 1 MiB body limit.
- **UI/UX Compatibility Shim:** `python mcp/server.py` delegates to `src/openclone/mcp/uiux_tools.py` for hosts expecting the 6-tool UI/UX endpoint (`openclone-uiux` in `.mcp.json`).

---

## 14. MCP Tools Reference (7 Core + 6 UI/UX = 55 Total)

The unified server registers **55** tools by default (**49** core/extended + **6** UI/UX), plus **30** `canonical_registry` tools when `include_canonical=true`:

- **7 Core Governed Tools** (annotated with `readOnlyHint`, `destructiveHint`, `idempotentHint`; return `structuredContent`):
  1. `openclone_get_status` — Project, ledger, and framework status
  2. `openclone_search_knowledge` — Search domains, engines, workflows, and skills
  3. `openclone_explain_concept` — Retrieve canonical concept & specification explanations
  4. `openclone_run_workflow` — Execute or inspect workflow (`WF-001`..`WF-015`) contracts
  5. `openclone_validate_project` — Run repository/project structure and gate checks
  6. `openclone_get_guidance` — Retrieve domain-specific engineering & security guidance
  7. `openclone_list_capabilities` — List verified capabilities, teams, and tools
- **6 UI/UX & Website Quality Tools** (`src/openclone/mcp/uiux_tools.py`):
  1. `audit_page` — Run static UI/UX auditors against a target HTML/CSS/JS file
  2. `audit_website` — Multi-route website quality audit (Modes A–D)
  3. `check_contrast` — WCAG 2.2 AA & APCA `|Lc|` contrast verification
  4. `generate_floorplan` — Generate 12 / 8 / 4-column A–D pre-build floorplan
  5. `validate_tokens` — Validate W3C DTCG `tokens/tokens.dtcg.json` & CSS pairs
  6. `list_findings` — Query the 22-rule failure catalog (`catalog/errors.json`)

---

## 15. Supported AI Host Integrations

Host configurations are generated and verified via `tools/build_adapters.py` and `tools/check_adapters.py`:
- **Directly Verified Repo Host Configs:** Google Antigravity (`plugin.json`, `adapters/antigravity/`), Claude Code (`.claude-plugin/`, `.claude/`, `CLAUDE.md`, `adapters/claude-code/`), OpenAI Codex (`.codex-plugin/`, `adapters/codex/`), Cursor (`.cursor/`, `adapters/cursor/`), Generic MCP (`.mcp.json`, `adapters/generic-mcp/`).
- **Additional Generated Rule/Adapter Targets:** Windsurf (`.windsurf/`), GitHub Copilot (`.github/`), Gemini CLI (`GEMINI.md`), VS Code (`adapters/vscode/`), Zed (`adapters/zed/`).
- **Configuration-Prepared / Account-Gated Chat Interfaces:** ChatGPT (`adapters/chatgpt/openapi.json`, `ai-plugin.json`), Claude Web, and Gemini Web (require user account/plan features for Custom GPTs, Projects, or MCP connectors).

---

## 16. Chat Compatibility (ChatGPT, Claude, Gemini)

- **ChatGPT:** Prepared via `adapters/chatgpt/openapi.json` and `adapters/chatgpt/ai-plugin.json` (or Streamable HTTP MCP when hosted with `OPENCLONE_MCP_TOKEN`).
- **Claude Web / Projects:** Paste generated system/project instructions from `tools/build_adapters.py` (`dist/claude-project-instructions.md` or `dist/claude-free-user-prompt.txt`); in chat-only mode without shell execution, outputs the verification checklist and notes `Automated audit was NOT executed.`
- **Gemini Web / Gems:** Compatible with `GEMINI.md` rules and generated prompt bundles.

---

## 17. AI Coding IDE Compatibility

| IDE / Tool | Native Integration | Status |
|---|---|---|
| **Google Antigravity** | `plugin.json`, `.agent-plugin/`, `adapters/antigravity/` | Directly verified in repo |
| **Claude Code** | `CLAUDE.md`, `.claude-plugin/`, `.claude/`, `.mcp.json` | Directly verified in repo |
| **OpenAI Codex** | `.codex-plugin/`, `.agents/`, `adapters/codex/` | Directly verified in repo |
| **Cursor** | `.cursor/rules/uiux.mdc`, `adapters/cursor/`, `.mcp.json` | Directly verified in repo |
| **Gemini CLI / Windsurf / Copilot / Zed** | `GEMINI.md`, `.windsurf/`, `.github/`, `adapters/zed/` | Generated & drift-checked by `check_adapters.py` |

---

## 18. Installation & Setup

**Prerequisites:** Python `>= 3.10` (Git recommended; Node.js optional for JS governance tests).

```powershell
git clone https://github.com/MK-1603/OpenClone.git
cd OpenClone
pip install -e ".[dev]" --no-build-isolation
python -c "import src.openclone as oc; print('OpenClone ' + oc.__version__)"
```

*(Zero mandatory runtime dependencies: `pip install -e . --no-deps --no-build-isolation` works with Python stdlib alone.)*

---

## 19. MCP Configuration

Root [`.mcp.json`](.mcp.json) defines both the unified server and backward-compatible UI/UX shim:

```json
{
  "mcpServers": {
    "openclone": {
      "command": "python",
      "args": ["-m", "src.openclone.mcp.server"]
    },
    "openclone-uiux": {
      "command": "python",
      "args": ["mcp/server.py"]
    }
  }
}
```

For remote/HTTP clients, start Streamable HTTP with token auth:
```powershell
$env:OPENCLONE_MCP_TOKEN = "<strong-random-token>"
python -m src.openclone.mcp.server --http --host 127.0.0.1 --port 8765
```

---

## 20. Host Configuration Guides

- **Google Antigravity:** `agy plugin install https://github.com/MK-1603/OpenClone` (or open repo with `plugin.json` & `.mcp.json`).
- **Claude Code:** `claude mcp add openclone python -m src.openclone.mcp.server` (`CLAUDE.md` and `.claude/commands/openclone/` load automatically).
- **OpenAI Codex:** Uses `.codex-plugin/plugin.json` and `adapters/codex/` with `.mcp.json`.
- **Cursor:** Enable `.mcp.json`; `.cursor/rules/uiux.mdc` attaches automatically to web files.
- **Gemini CLI:** Uses `GEMINI.md` and `.mcp.json`.
- **ChatGPT (Custom GPT / Actions):** Import `adapters/chatgpt/openapi.json` and configure `OPENCLONE_MCP_TOKEN` if connecting over Streamable HTTP.

---

## 21. Example Workflows

1. **New Feature Implementation:** Connect MCP -> call `openclone_get_guidance` & `openclone_run_workflow` -> initialize/approve plan -> implement in topological order -> verify with `pytest` and `openclone_validate_project`.
2. **UI/UX Pre-Build & Audit Loop:** Call `generate_floorplan` (A–D Gate) -> build with `tokens/tokens.css` -> run `audit_page` / `audit_website` -> fix findings (avoiding `list_findings` wrong fixes) until score `>= 90` and `0` criticals.
3. **Brownfield Assessment:** Run `python tools/openclone_runtime/project.py assess --project <dir>` or MCP `openclone_get_status` before planning changes.

---

## 22. Security Model

- **Policy & Governance:** [SECURITY.md](SECURITY.md) and [`security/README.md`](security/README.md).
- **Pinned Scanners (`security/scanners.lock.json`):** 14 external security tools and CI actions pinned to 40-character commit SHAs (Trivy, TruffleHog, Semgrep, Nuclei, Strix, PyRIT, NVIDIA SkillSpector, ClamAV, etc.). Tools are **not** bundled; they are invoked externally.
- **Release Gate (`security/policies/release-gate.json`):** Blocks release on `BLOCKER`/`CRITICAL`/`HIGH` open findings or unverified tasks.
- **Transport & Subprocess Hardening:** `argv`-only subprocesses (`shell=False`), regex secret redaction, strict path containment, `Origin` check + `hmac.compare_digest` Bearer auth on HTTP MCP.

---

## 23. Testing & Validation

```powershell
python -m pytest tests/ -q --tb=short
python tools/validate_repository.py
python tools/check_links.py
python tools/check_adapters.py
python tools/scan_secrets.py --mode tracked
```

---

## 24. Project Structure

```text
OpenClone/
├── src/openclone/         # Python 3.10+ stdlib-only core & unified MCP server
├── mcp/                   # Backward-compatible UI/UX MCP shim (mcp/server.py)
├── framework/             # 31 domains, 56 engines, 15 workflows, 27 JSON schemas
├── workforce/             # 73 workers, 12 teams, 3 contracts
├── agents/                # 26 agent role specifications
├── skills/                # 96 engineering & UI/UX skills (incl. taste-skill, uiux-audit)
├── core/                  # Canonical UI/UX SSoT modules (00..10)
├── tokens/                # W3C DTCG tokens (tokens.dtcg.json -> tokens.css)
├── catalog/               # Machine-readable UI failure catalog (errors.json)
├── rules/                 # Agent rules, anti-slop, evidence, precedence
├── blueprints/            # Project-type & component-family blueprints
├── adapters/              # Multi-host plugin/rule/MCP configs
├── integrations/          # Python tool adapters, manifests & Stitch integration
├── security/              # scanners.lock.json, release-gate.json, operations/
├── tools/                 # validate_repository.py, check_links.py, build_adapters.py, scan_secrets.py
├── docs/                  # Technical documentation & guides
└── tests/                 # Automated pytest suite
```

---

## 25. Development Guidelines

- Follow [`AGENTS.md`](AGENTS.md) and [`CONVENTIONS.md`](CONVENTIONS.md) / [`GEMINI.md`](GEMINI.md).
- Keep core runtime free of mandatory third-party dependencies (`pyproject.toml` `dependencies = []`).
- Run `python tools/build_adapters.py` after any change to `core/`, `tokens/`, or `catalog/errors.json`, and verify with `python tools/check_adapters.py`.
- Verify `python tools/check_links.py` and `python tools/validate_repository.py` pass with exit code `0`.

---

## 26. Limitations

- **No Bundled Sandbox or Scanner Binaries:** OpenClone does not bundle container/VM sandboxes or external security scanners (`trivy`, `semgrep`, `trufflehog`); operators install pinned tools externally.
- **No Live Model API Execution:** Core runtime does not call external LLM APIs autonomously; AI hosts drive execution via MCP.
- **Chat-Only Environments:** Web chat interfaces without tool/shell access cannot execute automated audits locally and must report `Automated audit was NOT executed.`

---

## 27. Roadmap

- Automated `.aisdf/` -> `.openclone/` state ledger migration tooling (`openclone-upgrade-v1`).
- Expanded multi-host Streamable HTTP MCP presets and OAuth/OIDC gateway templates.
- Additional deterministic domain evaluators across backend, database, and infrastructure blueprints.

---

## 28. Contributing

Contributions are welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) before opening a pull request. All changes must preserve truthful maturity labels and pass `pytest`, `validate_repository.py`, `check_links.py`, and `scan_secrets.py`.

---

## 29. License

Released under the [MIT License](LICENSE). Third-party notices and copyleft isolation policies are documented in [`NOTICE`](NOTICE) and [`docs/legal/THIRD_PARTY_LICENSES.md`](docs/legal/THIRD_PARTY_LICENSES.md).

---

## 30. Version 1.0.0 Release Info

- **Version:** `1.0.0` (authoritative source: [`VERSION`](VERSION), [`pyproject.toml`](pyproject.toml), [`openclone.manifest.json`](openclone.manifest.json))
- **Release Date:** 2026-12-08 (see [`CHANGELOG.md`](CHANGELOG.md))
- **MCP Entrypoint:** `python -m src.openclone.mcp.server` (STDIO) / `--http --host 127.0.0.1 --port 8765` (Streamable HTTP)
