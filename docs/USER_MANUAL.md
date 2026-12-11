# OpenClone 3.0.1 User Manual

## 1. Launching OpenClone
- **Windows Standalone:** Run `release\windows\openclone.exe` (or `dist\windows\OpenClone.exe`) from PowerShell, CMD, Windows Terminal, or VS Code integrated terminal.
- **Portable:** Extract `OpenClone-Portable-x64.zip` and run `.\OpenClone.exe`.
- **Source / Developer:** Run `.\bin\openclone.ps1` or `python -m openclone`.

## 2. First-Time Setup & Diagnostics
1. Run `openclone setup` to initialize your user configuration directory and manifest.
2. Run `openclone doctor` to verify system health across all 14 diagnostic categories.
3. Optional providers (`chatgpt`, `claude`, `openai`, `github`) are never required for installation.

## 3. Connecting AI & Developer Accounts
- **ChatGPT (OAuth + Dynamic Registration):** `openclone chatgpt connect [--plan-usage]`
- **Claude (CLI or API):** `openclone claude connect [--api-key <key>]`
- **OpenAI API:** `openclone openai connect [--key <key>]`
- **GitHub (via `gh` CLI):** `openclone github connect`
- **Switch Active AI Provider:** `openclone provider use <chatgpt|claude|openai>`

## 4. User Data & Configuration Layout
- **Configuration:** `%APPDATA%\OpenClone\config\` (or `$OPENCLONE_CONFIG_DIR`)
- **Credentials:** Windows Credential Manager (`keyring`) or DPAPI (`vault/`)
- **Logs / Cache / Projects / Sessions:** `%LOCALAPPDATA%\OpenClone\{logs,cache,projects,sessions}`

## 5. Updating & Uninstalling
- `openclone update check` / `openclone setup --repair` preserves user configuration and project workspaces.
- `openclone uninstall` preserves user configuration, credentials, and workspaces by default.
