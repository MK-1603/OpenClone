# Universal Browser & Application Manager

`ApplicationRegistry` (`src/openclone/accounts/apps.py`) and `BrowserManager` (`src/openclone/accounts/browser.py`) provide centralized, provider-neutral web application registration, multi-browser detection, and safe launching.

## Built-In Application Registry
All built-in applications are defined in `BUILTIN_APPLICATIONS`:
`chatgpt`, `claude`, `gemini`, `github`, `google-ai-studio`, `huggingface`, `vercel`, `render`, `neon`, `cloudflare`, `openai`, `kimi`, `qwen`.

Custom applications are stored in user configuration (`~/.openclone/apps.json` or `$OPENCLONE_STATE_DIR/apps.json`) and cannot overwrite built-in definitions.

## Supported Browsers & Detection
- **Supported:** `chrome` (Google Chrome), `edge` (Microsoft Edge), `firefox` (Mozilla Firefox), `brave` (Brave).
- **Windows:** Registry `App Paths\<exe>` (`HKCU`/`HKLM`/`WOW6432Node`), standard `ProgramFiles`/`LocalAppData` paths, and `PATH`.
- **macOS:** `/Applications/*.app/Contents/MacOS/*` and `PATH`.
- **Linux:** `PATH` binary discovery (`google-chrome`, `microsoft-edge`, `firefox`, `brave-browser`, etc.).

## Commands
- **Applications:** `apps list`, `apps inspect <app>`, `apps open <app>`, `apps register --id <id> --name <name> --url <https://...>`, `apps configure <app>`, `apps remove <app>`, `apps status [app]`
- **Browsers:** `browser status`, `browser list`, `browser detect`, `browser default [browser]`, `browser profiles [browser]`, `browser configure`, `browser open <app>`
- **Compatibility:** `open <app> [--browser <chrome|edge|firefox|brave>] [--profile <name>]`

## Status Truthfulness & Security
- Opening a website sets `launch_status = "LAUNCHED"` and leaves `authentication_status = "UNKNOWN"` (unless verified independently via `UnifiedProviderRegistry`) and `integration_status = "NOT_CONNECTED"`.
- Only `https://` URLs with valid hostnames are permitted (`validate_app_url`, `BrowserURLValidator`).
- Subprocesses use argument arrays (`subprocess.Popen([exe, ...])`) with `stdin=DEVNULL`.
- Profile names are validated (`^[A-Za-z0-9 ._-]{1,64}$`), and OpenClone never reads browser cookies, passwords, or private profile data.
