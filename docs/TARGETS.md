# Verified AI Tool & IDE Targets (`docs/TARGETS.md`)

**Verification Date:** `2026-12-07`  
**Policy:** Every path, frontmatter key, glob syntax, size limit, and loading behavior below was checked via web search on `2026-12-07`. Unconfirmed fields are explicitly marked `UNVERIFIED`.

| Tool / Platform | Rules File Path(s) | Frontmatter Keys | Glob Syntax | Size Limit | Loading Behavior | Tier | Status & Source |
|---|---|---|---|---|---|---|---|
| **Claude Code & claude.ai Skills** | `CLAUDE.md`, `.claude/skills/uiux-engineering/SKILL.md` | `name` (<=64), `description` (<=1024), `license`, `metadata` | `.claude/rules/` `paths: [...]` | `SKILL.md` <500 lines (~5k tokens); `CLAUDE.md` ~200 lines rec. | `CLAUDE.md` session-start; `SKILL.md` progressive disclosure | `standard` (`<=12 KB`) | **VERIFIED** (`agentskills.io`, `claude.com` 2026-12-07) |
| **Cursor** | `.cursor/rules/uiux.mdc` | `description`, `globs`, `alwaysApply` | Array/comma globs (`**/*.tsx`, etc.) | Soft rec. <500 lines (no hard cap documented) | Glob-triggered or `alwaysApply: false` | `standard` (`<=12 KB`) | **VERIFIED** (`cursor.com` 2026-12-07) |
| **Windsurf** | `.windsurf/rules/uiux.md` | `trigger` (`always_on`, `glob`, `model_decision`, `manual`), `globs` | Glob string | **Hard cap: 12,000 chars** per workspace rule file | Truncated past 12,000 chars | `standard` (`<=12 KB`, <11.5k chars) | **VERIFIED** (Windsurf docs 2026-12-07) |
| **GitHub Copilot (Repo)** | `.github/copilot-instructions.md` | None (plain Markdown) | N/A (repo-wide) | `UNVERIFIED` hard cap | Always-on additive | `lite` (`<=4 KB`) | **VERIFIED** (`github.com` 2026-12-07) |
| **GitHub Copilot (Scoped)** | `.github/instructions/uiux.instructions.md` | `applyTo`, `description` | Comma-separated globs (`**/*.html,**/*.css,...`) | `UNVERIFIED` hard cap | Merged when editing matching files | `standard` (`<=12 KB`) | **VERIFIED** (`github.com` 2026-12-07) |
| **OpenAI Codex / AGENTS.md** | `AGENTS.md` | None (plain Markdown) | N/A (root / dir hierarchy) | `UNVERIFIED` hard cap | Loaded at agent start | `standard` (`<=12 KB`) | **VERIFIED** (`agents.md`, `aaif.io` 2026-12-07) |
| **Gemini CLI** | `GEMINI.md` | None (plain Markdown) | N/A (hierarchical) | Context-window bound | Hierarchical context injection | `standard` (`<=12 KB`) | **VERIFIED** (`geminicli.com` 2026-12-07) |
| **Cline** | `.clinerules/uiux.md` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | Workspace rule directory | `standard` (`<=12 KB`) | **PARTIAL** (path verified, frontmatter/cap `UNVERIFIED`) |
| **Continue** | `.continue/rules/uiux.md` | `UNVERIFIED` (YAML `globs`/`alwaysApply` varies by version) | `UNVERIFIED` | `UNVERIFIED` | Workspace rule directory | `standard` (`<=12 KB`) | **PARTIAL** (`continue.dev` path verified; cap `UNVERIFIED`) |
| **Zed** | `.rules` | None (plain Markdown) | N/A | `UNVERIFIED` | Injected in Zed Agent panel | `standard` (`<=12 KB`) | **VERIFIED** (`zed.dev` 2026-12-07) |
| **Aider** | `CONVENTIONS.md` | None (plain Markdown) | N/A (loaded via CLI / `.aider.conf.yml`) | `UNVERIFIED` | Read-only chat context | `standard` (`<=12 KB`) | **VERIFIED** (`aider.chat` 2026-12-07) |
| **JetBrains AI Assistant** | `.aiassistant/rules/uiux.md` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | Chat/project rules directory | `standard` (`<=12 KB`) | **PARTIAL** (`jetbrains.com` path verified; cap `UNVERIFIED`) |
| **VS Code** | `.vscode/extensions.json`, `.vscode/settings.json` | JSON | N/A | N/A | Recommends axe/stylelint/Playwright | Config | **VERIFIED** |
| **Kiro** | `.kiro/steering/uiux.md` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | Workspace steering directory | `standard` (`<=12 KB`) | **PARTIAL** (`kiro.dev` path verified; cap `UNVERIFIED`) |
| **Roo Code** | `.roo/rules/uiux.md` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | Workspace rule directory | `standard` (`<=12 KB`) | **PARTIAL** (path verified; cap `UNVERIFIED`) |
| **Trae** | `.trae/rules/uiux.md` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | Workspace rule directory | `standard` (`<=12 KB`) | **PARTIAL** (`trae.ai` path verified; cap `UNVERIFIED`) |
| **ChatGPT / Custom GPTs** | `dist/custom-gpt-instructions.txt` (paste-in) | Plain text | N/A | **5,000 chars** (Custom Instr. Paid) / **8,000 chars** (Custom GPT) | Paste-only | `lite` (`<=4 KB`) | **VERIFIED** (`openai.com` 2026-12-07) |
| **Claude Projects** | `dist/claude-project-instructions.md` (paste-in) | Markdown | N/A | Token-shared (200k window) | Paste-only + knowledge upload (`dist/uiux-skill.zip`) | `full` / `standard` | **VERIFIED** (2026-12-07) |
| **Gemini Gems** | `dist/system-prompt.full.txt` (paste-in) | Plain text | N/A | Token-bound | Paste-only | `full` | **VERIFIED** (`google.dev` 2026-12-07) |
| **Perplexity Spaces** | `dist/system-prompt.lite.txt` (paste-in) | Plain text | N/A | **4,000 chars** | Paste-only | `lite` (`<=4 KB`) | **VERIFIED** (2026-12-07) |
