# Claude Integration (Claude Code CLI & Anthropic API)

OpenClone supports Claude (`src/openclone/accounts/claude.py`) through two distinct, non-interchangeable authentication paths:

1. **Claude Code CLI (`claude`):**
   - Detects `claude` on `PATH` across Windows, Linux, and macOS.
   - Reuses existing `claude auth status` when already logged in, or runs `claude auth login` (`--sso`, `--console`, `--email`).
   - If `claude` is not installed, provides official installation commands (`irm https://claude.ai/install.ps1 | iex` / `winget install Anthropic.ClaudeCode` on Windows) and offers `ANTHROPIC_API_KEY` as an alternative.
   - Never reads undocumented internal CLI credential files.

2. **Anthropic API (`ANTHROPIC_API_KEY`):**
   - Stores API keys securely via `CredentialSecurityManager` (`keyring` / Windows DPAPI) or `ANTHROPIC_API_KEY` env var.
   - Supports `/v1/models` discovery, `/v1/messages` generation, and SSE streaming.

## Commands
- `claude connect [--api-key <key>] [--sso] [--console]`
- `claude status`
- `claude models`
- `claude test [prompt]`
- `claude config [--model <model>]`
- `claude disconnect`
- `provider list` / `provider use <chatgpt|claude|openai>`
