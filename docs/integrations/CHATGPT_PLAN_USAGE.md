# ChatGPT Plan Usage Permissions

Sign in with ChatGPT distinguishes **identity authentication** (`openid profile email`) from **plan usage permission** (`offline_access resource.invoke chatgpt.tokens.use.direct` with `resource=https://api.openai.com/v1`).

## Enforcement Rules
- Identity sign-in alone **never** enables model inference.
- Not all ChatGPT subscriptions or OAuth applications are eligible for `chatgpt.tokens.use.direct`.
- `chatgpt test` and `chatgpt models` require `plan_usage_granted == True`; otherwise OpenClone returns `NOT_AUTHORIZED`.
- HTTP `429` responses are surfaced as plan usage-limit errors in `chatgpt usage`.
