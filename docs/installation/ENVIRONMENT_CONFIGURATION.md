# Environment Configuration

OpenClone supports `.env` files, OS environment variables, and secure credential storage (`keyring` / Windows DPAPI).

## Using `.env.example`
```powershell
Copy-Item .env.example .env
```
Edit `.env` to set only the optional variables you need:
- **Application:** `OPENCLONE_ENV`, `OPENCLONE_LOG_LEVEL`, `OPENCLONE_WORKSPACE_ROOT`, `OPENCLONE_CONFIG_DIR`, `OPENCLONE_DATA_DIR`, `OPENCLONE_HOME`, `OPENCLONE_PORTABLE`, `NO_COLOR`
- **AI Providers (Optional):** `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `GOOGLE_API_KEY`, `KIMI_API_KEY`, `DASHSCOPE_API_KEY`, `OPENCLONE_CHATGPT_CLIENT_ID`
- **Database / Cache / Storage / Deployment (Optional):** `DATABASE_URL`, `REDIS_URL`, `CLOUDINARY_*`, `GITHUB_TOKEN`, `VERCEL_TOKEN`, `RENDER_API_KEY`, `RESEND_API_KEY`

## Security Rules
- Never bundle `.env` or secrets into `OpenClone.exe`.
- Prefer `openclone openai connect` / `openclone github connect` / `openclone chatgpt connect` so secrets stay in Windows Credential Manager or DPAPI.
- Run `openclone doctor --category security` to validate configuration without printing secret values.
