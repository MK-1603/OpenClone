# Credential Security

`CredentialSecurityManager` (`src/openclone/accounts/security.py`) protects OAuth sessions and API keys.

## Storage Priority
1. **OS Credential Store (`keyring`)** — Windows Credential Manager / macOS Keychain / Linux SecretService.
2. **Windows DPAPI Vault** — `CryptProtectData` (CurrentUser scope) under `~/.openclone/vault/*.dpapi` when `keyring` is unavailable on Windows.
3. **Environment Variables** — Supported for automation (e.g., `OPENAI_API_KEY`, `OPENCLONE_CHATGPT_CLIENT_ID`).
4. **Session Memory** — Fallback with explicit warning when no OS credential store is available.

## Guarantees
- Plaintext secrets are never written to ordinary JSON config files.
- `redact_secrets()` masks `sk-...`, `ghp_...`, `gho_...`, `github_pat_...`, and `Bearer ...` tokens in errors and logs.
