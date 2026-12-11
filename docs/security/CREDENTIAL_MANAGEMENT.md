# OpenClone 1.0.0 — Credential Management

- **Windows Credential Storage:** Encrypted via Windows DPAPI (`windows-dpapi`) under the active user's `%APPDATA%\OpenClone\auth` directory.
- **Environment Variables:** Supported for non-interactive/CI workflows (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `GITHUB_TOKEN`, `VERCEL_TOKEN`).
- **Never Committed:** `.env`, `.env.local`, OAuth tokens, and private keys are excluded from Git and verified by `tools/scan_secrets.py`.
