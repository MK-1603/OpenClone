# ChatGPT Browser Integration

`chatgpt open` and `browser open chatgpt` open `https://chatgpt.com` in Google Chrome (`--new-tab`) via `BrowserManager`.

## Separation of Concerns
- Opening ChatGPT in the browser does **not** authenticate OpenClone with OpenAI APIs or grant plan usage permissions.
- OpenClone never reads or claims access to ChatGPT web conversation history.
- If Google Chrome is unavailable, `BrowserLauncher` falls back to the OS default browser and emits a warning.
