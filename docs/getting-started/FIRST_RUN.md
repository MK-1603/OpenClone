# First Run Guide — OpenClone 1.0.0

On first run, OpenClone initializes user configuration and state directories outside the repository/install binary location:
- **Config Directory:** `%APPDATA%\OpenClone` (or `$OPENCLONE_CONFIG_DIR`)
- **Data / Logs Directory:** `%LOCALAPPDATA%\OpenClone` (or `$OPENCLONE_DATA_DIR`)

## Recommended First-Run Sequence
1. Run `openclone doctor` to verify Python runtime, Command Registry (`144` commands), Agent Registry (`16` agents), Security Guards, and Storage Providers.
2. Run `openclone setup` to initialize configuration files without modifying project source files.
3. Optionally connect providers (`openclone github connect`, `openclone openai connect`, `openclone vercel connect`, `openclone chatgpt connect`, `openclone claude connect`).
4. Start an interactive session with `openclone` or `openclone --desktop`.
