# API Security

- API keys are read from environment variables or OS `keyring` (or session memory); never written to `ai_config.json`, source code, or logs.
- `mask_secret()` masks keys in all status displays.
