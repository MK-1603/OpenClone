# OpenClone 1.0.0 — Complete User Guide

**OpenClone 1.0.0** is an open-source AI software engineering platform that unifies a **Command-Line Interface (`openclone`)**, a **Dedicated Windows Desktop Terminal (`OpenClone-Terminal.exe`)**, **16 Specialist Agents**, **73 Workforce Definitions**, **149 Registered Commands**, and **Provider-Neutral AI & Cloud Integrations** behind a single Python core (`src/openclone/`).

> **Quick Links**
> - [End-to-End User Guide](../USER_GUIDE.md)
> - [MCP & Host Adapter Installation](INSTALL.md)
> - [Windows Installation Guide](installation/WINDOWS_INSTALLATION.md)
> - [Repair Guide](installation/REPAIR_GUIDE.md)

---

## 1. Local System Installation

Choose the installation method that fits your workflow. All methods use the exact same Python core, configuration directory, and credential store.

### Option A: Windows Installer (`OpenClone-Setup-x64.exe`) — Recommended for Windows Users
1. Download `OpenClone-Setup-x64.exe` from [GitHub Releases](https://github.com/MK-1603/OpenClone/releases) (or build it locally from source using `.\build-windows.ps1`).
2. Run `OpenClone-Setup-x64.exe` and choose your install scope:
   - **Per-User (No Admin Required):** `%LOCALAPPDATA%\Programs\OpenClone`
   - **All Users (UAC Elevation):** `C:\Program Files\OpenClone`
3. Launch **OpenClone Terminal** from the Start Menu, or run `openclone` in PowerShell / CMD / Windows Terminal.

### Option B: Portable Windows Distribution (`OpenClone-Portable-x64.zip`)
1. Download or build `OpenClone-Portable-x64.zip`.
2. Extract it to any folder (for example, `D:\Tools\OpenClone`).
3. Run `OpenClone-Terminal.exe` for the desktop app, or `openclone.exe` from your terminal.

### Option C: Local Python Source / Editable Install (Windows, macOS, Linux)
Requires **Python 3.10+** (verified on Python 3.15.0) and **Git**. Zero mandatory third-party runtime dependencies are required.

```powershell
git clone https://github.com/MK-1603/OpenClone.git
cd OpenClone
pip install -e . --no-deps --no-build-isolation
openclone --version
# Expected: OpenClone 1.0.0
```

> **Optional Extras:**
> - Development & test tools: `pip install -e ".[dev]"` (`pytest`, `jsonschema`)
> - Document ingestion (PDF/Word/Excel): `pip install -e ".[documents]"`

### Building the Windows Binaries & Installer Locally (Optional)
If you want to build `openclone.exe`, `OpenClone-Terminal.exe`, `OpenClone-Setup-x64.exe`, and `OpenClone-Portable-x64.zip` yourself from the repository:
```powershell
.\build-windows.ps1
```
Output artifacts are placed in `OpenClone-Release-1.0.0/`.

---

## 2. First Launch & System Verification

After installing, run these commands once to initialize your user profile and verify everything is healthy:

```powershell
openclone --version        # Confirm OpenClone 1.0.0
openclone setup            # Initialize user config & manifest
openclone install verify   # Verify worker contracts, templates & resources
openclone doctor           # Run 14-category system diagnostics
openclone status           # View live framework, registry & workspace status
```

If `openclone doctor` reports any missing user directories or layout issues, run:
```powershell
openclone doctor --fix
openclone install repair
```

---

## 3. Using the OpenClone Desktop App (`OpenClone-Terminal`)

OpenClone includes a dedicated standalone Windows desktop application (`OpenClone-Terminal.exe`) that shares the exact same core engine, registries, and provider credentials as the CLI.

### How to Launch the App
- **From Start Menu / Explorer:** Launch `OpenClone-Terminal.exe`.
- **From any terminal:**
  ```powershell
  openclone --desktop
  openclone --desktop --project "D:\path\to\your\project"
  ```

### App Features
- **Sidebar Views:** `Overview`, `Terminal`, `Agents`, `Skills`, `Providers`, `Projects`, `Registry`, `Logs`, and `Settings`.
- **Multi-Tab Terminal:** Open **OpenClone Console** tabs alongside **Git Bash**, **Windows PowerShell**, **PowerShell 7**, or **CMD** (powered by Windows ConPTY).
- **Keyboard Shortcuts:**
  - `Ctrl+T` — New terminal tab
  - `Ctrl+L` — Clear active terminal buffer
  - `Ctrl+F` — Search terminal output
  - `Up` / `Down` — Command history
  - `Ctrl+C` — Interrupt running command

---

## 4. Using the CLI (Interactive & Direct Modes)

### Interactive Terminal Mode
Run `openclone` with no arguments to enter the interactive `OpenClone>` prompt:
```powershell
openclone
```
Inside the interactive prompt:
- Type `help` (or `hi` / `hello` / `hii`) to view all 14 command groups.
- Type `help <group>` (e.g. `help database`, `help ai`, `help git`) or `help <command>` for detailed usage.
- Type `clear` (or `cls`) to clear the screen, `history` to view recent commands, and `exit` to quit.

### Direct Command Mode
Run any command directly from your system shell:
```powershell
openclone <command> [arguments] [flags]
```
*(Backward-compatible alias `aisdf` is also registered and maps to the exact same engine.)*

---

## 5. Common Workflows

### A. Inspect or Initialize a Project
```powershell
openclone workspace inspect              # Inspect current directory & git repo
openclone projects inspect               # Detect languages, frameworks & scripts
openclone projects analyze               # Run full reverse-engineering analysis
openclone projects create --name MyApp   # Initialize a governed OpenClone project
```

### B. Connect AI Providers & Run Prompts
All AI providers are optional and isolated. Connect only what you use:
```powershell
# Connect providers
openclone openai connect                 # Uses OPENAI_API_KEY or secure prompt
openclone chatgpt connect                # Official Sign in with ChatGPT OAuth
openclone claude connect                 # Claude Code CLI or ANTHROPIC_API_KEY

# Check status, models & switch default
openclone providers list
openclone provider use openai
openclone models

# Run prompts & research
openclone ask "Review my API error handling strategy"
openclone ai compare "Compare Redis vs in-memory caching for this app"
openclone research "FastAPI JWT refresh token best practices"
```

### C. Agents, Skills & Engineering Workflows
```powershell
openclone agents list                    # View all 16 specialist agents
openclone agents inspect architect       # Inspect an agent's role & contract
openclone agents run "Design REST API"   # Route a task to the right specialist

openclone skills list                    # List available skills
openclone workflows list                 # List engineering workflows
openclone workflows run "Add OAuth2"     # Execute a requirement through workflows
```

### D. Design Systems & UI/UX Auditing
```powershell
openclone design inspect                 # Inspect design direction & specs
openclone design generate                # Generate 16 design docs + DESIGN_TOKENS.json
openclone design audit                   # Run accessibility & motion design audit
```

### E. Security, Testing & Quality Gates
```powershell
openclone test run                       # Run automated verification tests
openclone security scan                  # Run secret scanner across tracked files
openclone auth verify                    # Run RBAC & escalation checks
openclone audit                          # Run capability & preservation audit
```

### F. Git, GitHub & Deployment (`ship`)
Write/destructive operations use explicit approval gates (`--approved`):
```powershell
openclone git status
openclone git review                     # Git-aware diff code review
openclone git commit --approved

openclone github connect                 # Connect GitHub via gh CLI
openclone vercel connect                 # Connect Vercel
openclone connections list               # List GitHub, Vercel & Render status

openclone ship --dry-run                 # Preview release plan without changes
openclone ship preview                   # Run preview deployment
openclone ship production --approved     # Approval-gated production deployment
```

---

## 6. Configuration, Secrets & Data Preservation

- **User Config Directory:** `%APPDATA%\OpenClone` (override with `OPENCLONE_CONFIG_DIR`)
- **User Data, Logs & Sessions:** `%LOCALAPPDATA%\OpenClone` (override with `OPENCLONE_DATA_DIR`)
- **Environment Variables:** Copy [.env.example](../.env.example) to `.env` for local overrides (`.env` is gitignored; never commit real keys).
- **Secret Storage:** Provider keys and tokens are stored via Windows Credential Manager / DPAPI (`vault/`), never in plain-text repo files.
- **Safe Upgrades & Uninstalls:** `openclone install update`, `openclone install repair`, and `openclone uninstall` preserve your config, credentials, projects, sessions, and logs by default.

---

## 7. Upgrading OpenClone (Preserving User Data)

Upgrading OpenClone **never overwrites** your user configuration (`%APPDATA%\OpenClone`), stored credentials, projects, logs, or sessions.

### Upgrade from Git / Editable Python Install
```powershell
cd OpenClone
git pull origin main
pip install -e . --no-deps --no-build-isolation --upgrade
openclone install repair
openclone install verify
openclone doctor
```

### Upgrade via Windows Installer (`OpenClone-Setup-x64.exe`)
1. Close any running `OpenClone-Terminal.exe` or `openclone.exe` instances.
2. Run the new `OpenClone-Setup-x64.exe` over your existing install directory (`%LOCALAPPDATA%\Programs\OpenClone` or `C:\Program Files\OpenClone`).
3. Verify the upgrade:
   ```powershell
   openclone --version
   openclone install verify
   ```

### Upgrade Portable Distribution (`OpenClone-Portable-x64.zip`)
1. Extract the new `OpenClone-Portable-x64.zip` into a fresh folder (or overwrite the old portable binaries).
2. Run `openclone install verify` — your settings and credentials in `%APPDATA%\OpenClone` are automatically preserved.

### Check Updates from CLI
```powershell
openclone update check
openclone install update
```

---

## 8. Troubleshooting & Repair

| Symptom / Error | Cause | Fix |
| --- | --- | --- |
| `[WinError 5] Access is denied` during Windows install | Installing to `C:\Program Files\OpenClone` without Administrator privileges | Use the default per-user path `%LOCALAPPDATA%\Programs\OpenClone`, or approve the UAC elevation prompt for All Users |
| `'openclone' is not recognized` in PowerShell / CMD | Python Scripts or OpenClone install folder is not on `PATH` | Re-run `OpenClone-Setup-x64.exe` (with Add to PATH enabled) or run `python -m openclone` |
| `Worker Contracts: ERROR` or `Package Integrity: FAIL` | Incomplete installation or missing bundled resources | Run `openclone install repair` and `openclone install verify` |
| `openclone doctor` reports config or directory warnings | Missing or outdated user data layout | Run `openclone doctor --fix` |
| ChatGPT OAuth or AI provider connection fails | Missing `OPENCLONE_CHATGPT_CLIENT_ID` / API key or expired token | Run `openclone config validate`, `openclone providers list`, and reconnect with `openclone <provider> connect` |
| `OpenClone-Terminal.exe` shell tab fails to start | Requested shell (e.g. Git Bash or `pwsh`) is not installed | Switch tab shell to **Windows PowerShell** or **CMD**, or install Git for Windows |
| Commands fail unexpectedly in a workspace | Workspace policy, git state, or recent error in logs | Run `openclone logs errors` and `openclone report` to inspect diagnostics |

For additional details, see [REPAIR_GUIDE.md](installation/REPAIR_GUIDE.md) and [Troubleshooting Index](troubleshooting/README.md).
