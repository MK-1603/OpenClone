# Configuration Guide (v1.0.0)

OpenClone separates read-only bundle assets from mutable user configuration:

- **Config Directory:** `OPENCLONE_CONFIG_DIR` (defaults to `%APPDATA%\OpenClone` on Windows, `~/.openclone` on POSIX)
- **Data / Logs Directory:** `OPENCLONE_DATA_DIR` (defaults to `%LOCALAPPDATA%\OpenClone` on Windows, `~/.local/share/openclone` on POSIX)
- **Environment Template:** See [.env.example](../../.env.example) for optional variables (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `OPENCLONE_ENV`, `OPENCLONE_LOG_LEVEL`, `DATABASE_URL`).
