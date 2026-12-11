# Sign in with ChatGPT (OAuth 2.0 + OIDC + PKCE + Dynamic Registration)

OpenClone implements the official Sign in with ChatGPT OAuth 2.0 / OpenID Connect Authorization Code + PKCE flow against `https://auth.openai.com`.

## Protocol Details
- **Authorization Endpoint:** `https://auth.openai.com/api/accounts/authorize`
- **Token Endpoint:** `https://auth.openai.com/api/accounts/oauth/token`
- **Loopback Redirect:** Ephemeral `http://127.0.0.1:<port>/callback` listener (`LocalLoopbackListener`)
- **Dynamic Client Registration (Open-Source CLI Flow):** When `OPENCLONE_CHATGPT_CLIENT_ID` is unset, OpenClone uses `client_id=dynamic_agent_client`, `agent_name_hint=OpenClone`, and `ext_agent_host_id=urn:uuid:<host_id>` (persistent installation host ID), and retains the issued OAuth `client_id` per account separately from `dynamic_agent_client`.
- **Security Controls:** Cryptographic `state`, `nonce`, PKCE `S256`, and ID token `iss`/`aud`/`exp`/`nonce` validation.

## Multi-Account & Commands
- `chatgpt connect [--plan-usage]` — Starts browser OAuth authorization (identity-only by default, or requests `chatgpt.tokens.use.direct` + `resource.invoke` with `--plan-usage`).
- `chatgpt status` — Shows active account identity state and whether plan usage permission was granted.
- `chatgpt models` — Discovers models dynamically when plan usage is granted.
- `chatgpt test [prompt]` — Executes a Responses API check when plan usage is granted.
- `chatgpt accounts` — Lists all connected ChatGPT accounts.
- `chatgpt account switch <account-id>` — Switches active account (credentials remain isolated per account).
- `chatgpt disconnect` — Deletes stored OAuth tokens for the active account and updates provider state.
