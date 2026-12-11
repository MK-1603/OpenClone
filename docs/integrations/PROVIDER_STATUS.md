# Unified Provider Status

`UnifiedProviderRegistry` (`src/openclone/accounts/registry.py`) tracks `github`, `chatgpt`, and `openai` independently.

## Authentication States
- `NOT_INSTALLED` — Required CLI/runtime (e.g., `gh`) is missing.
- `NOT_CONFIGURED` — Credentials or client ID are not set.
- `AUTHENTICATING` — Interactive browser OAuth is in progress.
- `CONNECTED` — Provider authentication succeeded.
- `NOT_AUTHORIZED` — Credentials rejected (`401`/`403`) or required permission (`chatgpt.tokens.use.direct`) not granted.
- `EXPIRED` — Session or token expired.
- `FAILED` — Network, state-validation, or unexpected error.
- `DISCONNECTED` — Explicitly disconnected by user.

## Verification Milestones
Each provider independently tracks `browser_opened`, `account_authenticated`, `permissions_granted`, `provider_connected`, and `model_inference_verified`.
