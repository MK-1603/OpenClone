# OpenClone Usage — Provider Guide (v1.0.0)

OpenClone keeps provider authentication methods strictly isolated:
- **OpenAI API (`openclone openai connect`):** API key stored via Windows DPAPI or `OPENAI_API_KEY`.
- **ChatGPT (`openclone chatgpt connect`):** OAuth identity flow (`OPENCLONE_CHATGPT_CLIENT_ID`). On missing/invalid OAuth configuration, OpenClone reports the error and lists available alternatives without silently switching providers.
- **Claude (`openclone claude connect`):** Claude Code CLI or Anthropic API key (`ANTHROPIC_API_KEY`).
- **GitHub & Vercel:** `openclone github connect` and `openclone vercel connect`.
