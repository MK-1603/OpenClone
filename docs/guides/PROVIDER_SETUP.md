# Provider Setup Guide (v1.0.0)

All AI and deployment providers are **optional**. OpenClone operates cleanly in local control-plane mode even with zero providers connected.

## Supported Providers & Connections
- **OpenAI API:** `openclone openai connect` (or set `OPENAI_API_KEY`)
- **ChatGPT:** `openclone chatgpt connect`
- **Claude:** `openclone claude connect` (or set `ANTHROPIC_API_KEY`)
- **GitHub:** `openclone github connect` (supports `gh` CLI and multiple accounts)
- **Vercel:** `openclone vercel connect`

## Checking Status
```powershell
openclone providers list
openclone status
```
Credentials are stored via Windows DPAPI (`windows-dpapi`) or configured environment variables; secrets are never committed or logged.
