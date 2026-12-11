# Integration Troubleshooting

## `github connect` reports `NOT_INSTALLED`
Install GitHub CLI (`winget install --id GitHub.cli`) and restart your terminal.

## `github repo inspect` returns `NOT_AUTHORIZED`
Check repository permissions or run `openclone github connect` to refresh OAuth scopes.

## `chatgpt connect` reports `NOT_CONFIGURED`
Set `OPENCLONE_CHATGPT_CLIENT_ID` to a registered Sign in with ChatGPT OAuth client ID.

## `chatgpt test` reports `NOT_AUTHORIZED`
Your ChatGPT identity is signed in, but `chatgpt.tokens.use.direct` was not granted (either `--plan-usage` was not requested or your account/app is not eligible).

## `openai test` fails with `NOT_AUTHORIZED` or `RATE_LIMITED`
Verify `OPENAI_API_KEY` on `https://platform.openai.com` or check your API quota.
