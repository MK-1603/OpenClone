# OpenAI API Integration

OpenClone maintains `OpenAIProvider` completely separate from ChatGPT account OAuth. ChatGPT subscriptions do **not** include OpenAI Platform API billing.

## Components
- `OpenAIAuthentication` — Resolves `OPENAI_API_KEY` or stores keys via `CredentialSecurityManager`.
- `OpenAIConnectionValidator` — Verifies keys via `GET https://api.openai.com/v1/models`.
- `OpenAIModelRegistry` — Tracks discovered and selected OpenAI models.
- `OpenAIRequestManager` — Executes Responses API (`/v1/responses`) requests with non-streaming and SSE streaming support, timeouts, and retries.
- `OpenAIUsageMonitor` — Records token consumption and rate-limit events.

## Commands
- `openai connect [--key <api_key>]`
- `openai status`
- `openai models`
- `openai test [prompt]`
- `openai disconnect`
