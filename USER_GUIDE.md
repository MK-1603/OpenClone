# OpenClone Complete End-to-End User Guide (Idea -> Release)

This is the single complete manual for using **OpenClone** from a raw idea all the way through architecture, UI/UX design, governed implementation, global website quality auditing, verification, and production release.

---

## End-to-End Lifecycle (Idea -> Release)

```text
[1. Setup] -> [2. Idea & PIA Sets A-D] -> [3. UI/UX A-D Floorplan Gate]
     |                                                |
     v                                                v
[4. Init, Plan & Human Approve] --------> [5. Build (Frontend / API / DB / AI)]
                                                      |
                                                      v
[7. Verify, Gate & Release] <------------ [6. Test, 25-Auditor & Website Quality Loop]
```

---

## Stage 0 — Choose Your Setup Path

| Environment | How to Start | Terminal Needed? |
|---|---|---|
| **Claude Code / Claude Desktop** | Run `claude mcp add openclone python -m src.openclone.mcp.server` (`CLAUDE.md` & `.claude-plugin/` load automatically) | Yes |
| **Google Antigravity** | Run `agy plugin install https://github.com/MK-1603/OpenClone` (uses `plugin.json` & `adapters/antigravity/`) | Yes |
| **Cursor / Windsurf / Copilot / Codex / Gemini / Cline / Zed** | Run `python tools/build_adapters.py` and connect `.mcp.json` or `adapters/<host>/` | Yes |
| **ChatGPT Web / Custom GPT** | Use `adapters/chatgpt/openapi.json` and `adapters/chatgpt/ai-plugin.json` | No |

### Unified MCP Configuration (`.mcp.json`)
OpenClone provides a unified stdio MCP server:
- `openclone` (`python -m src.openclone.mcp.server`): Governed engineering control plane, task DAGs, ledger, verification, and UI/UX & Website Quality tools (`audit_page`, `audit_website`, `check_contrast`, `generate_floorplan`, `validate_tokens`, `list_findings`).

---

## Stage 1 — Idea Inception & Blueprint Synthesis (Sets A, B, C, D)

Turn a raw concept into a structured engineering specification before writing code:

1. **Set A (Primary & Baseline Features):** Core features, user stories, and market table stakes.
2. **Set B (Gaps, Risks & Bottlenecks):** Edge cases, security exposures, latency drags, and missing flows.
3. **Set C (Solutions & Tech Stack):** Concrete architecture choices, database model, and component tradeoffs.
4. **Set D (Master Product Blueprint):** Consolidated Single Source of Truth (`D = A + B + C`) serialized into `PROJECT.md` and `docs/`.

### Existing Project (Brownfield) Inspection
If you already have an existing codebase, inspect it first before planning changes using the MCP inspection tools or `tools/openclone_runtime/project.py assess --project ./my-app`.

---

## Stage 2 — UI/UX Design Tokens & Pre-Build A–D Floorplan Gate

Before writing HTML/CSS/UI code, complete the 4-part UI/UX Gate:
1. **Design Brief & 3 Reference Sites:** One sentence stating target user, primary outcome, and visual direction + 3 real reference site analyses.
2. **(A) Personas & Flows:** Primary/secondary personas plus happy, empty, loading, and error states.
3. **(B) 12 / 8 / 4-Column ASCII Floorplan:** Desktop (`1440px`), Tablet (`768px`), and Mobile (`390px`) using `--gutter` and `--nav-h`.
4. **(C) Semantic Tokens & Contrast:** Use [tokens/tokens.dtcg.json](tokens/tokens.dtcg.json) -> [tokens/tokens.css](tokens/tokens.css) (`>= 4.5:1` WCAG 2.2 AA and APCA `|Lc| >= 60`). Never hardcode hexes outside `:root` / `[data-theme]`.
5. **(D) Per-Project Verification Checklist:** Landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`), `>= 44px` targets, `:focus-visible`, `@media (hover: hover)`, and `@media (prefers-reduced-motion: reduce)`.

---

## Stage 3 — Project Initialization, Planning & Human Approval Gate

Initialize the deterministic workspace and tamper-evident audit ledger, register your task plan, and record human approval before execution:

```powershell
python tools/openclone_runtime/project.py init --project ./my-app --name "MyApp" --add-agents
python tools/openclone_runtime/project.py plan-create --project ./my-app --id P001 --title "Implement core feature"
python tools/openclone_runtime/project.py plan-hash --project ./my-app --plan .aisdf/plans/IMPLEMENTATION-PLAN-P001.md
```

Or invoke the equivalent MCP tools (`openclone_init_project`, `openclone_plan_tasks`, `openclone_approve_task`) from your connected AI host.

---

## Stage 4 — Governed Build & Implementation

Execute implementation in topological order (**Scaffold -> Frontend UI -> Backend APIs -> Database -> AI/ML**), enforcing `rules/anti-slop.md`, `rules/evidence.md`, and `core/` UI/UX invariants.

---

## Stage 5 — Automated Testing, UI/UX & Global Website Quality Loop

Run functional tests, the UI/UX audit suite, the 22-rule failure catalog ([catalog/errors.json](catalog/errors.json)), and the Global Website Quality Engine via MCP (`audit_page`, `audit_website`) or:

```powershell
# 1. Run project functional tests
python -m pytest tests/ -q

# 2. Single-page or folder UI/UX audit
python tools/run_audit.py --target ./my-app --out-dir audit-reports

# 3. Full multi-route Global Website Quality Audit (Modes A, B, C, or D)
python tools/run_website_audit.py --target ./my-app --mode A --out-dir audit-reports
```

### Preview Locally (Windows & macOS/Linux)
On Windows, port `8080` may fail with `WinError 10013` if reserved by Windows/Hyper-V. Bind explicitly to `127.0.0.1` on port `4173`:
```powershell
python -m http.server 4173 --bind 127.0.0.1 --directory examples/anvil-school
```
Open `http://127.0.0.1:4173/` in your browser.

---

## Stage 6 — Final Verification & Production Release Gate

Before tagging or deploying a release, verify every ledger hash, catalog schema, adapter, and test:

```powershell
python tools/validate_catalog.py
python tools/build_adapters.py
python tools/check_adapters.py
python tools/check_links.py
python -m pytest tests/ -q
python tools/validate_repository.py
```

---

## Quick Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `WinError 10013` on `http.server 8080` | Windows/Hyper-V reserved port | Run `python -m http.server 4173 --bind 127.0.0.1 --directory <dir>` |
| `Adapter drift detected` | Generated host files out of sync | Run `python tools/build_adapters.py` before `python tools/check_adapters.py` |
| `No module named src.openclone` | Running outside repo root | Run from repo root or `pip install -e .` |
| `NEEDS_APPROVAL` during governed task | High-risk action awaits human sign-off | Review plan and approve via MCP or `plan-hash` |
