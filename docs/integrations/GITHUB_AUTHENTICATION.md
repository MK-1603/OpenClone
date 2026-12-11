# GitHub Authentication

OpenClone authenticates with GitHub exclusively through the official GitHub CLI (`gh`) and browser-based OAuth (`gh auth login --web`).

## Security Rules
- OpenClone never prompts you to paste GitHub passwords or OAuth tokens into the terminal.
- Authentication tokens are never printed, logged, or stored in OpenClone JSON config files.
- Git operations are linked via `gh auth setup-git` after `gh auth status` succeeds.

## Commands
- `github connect [--ssh]` — Launches `gh auth login` (HTTPS by default, or SSH) and runs `gh auth setup-git`.
- `github status` — Runs `gh auth status` and `gh api user` and verifies Git credential helper configuration.
- `github account` — Displays safe account metadata (`login`, `name`, `html_url`).
- `github repos` — Lists accessible repositories via `gh repo list`.
- `github repo inspect <owner/repo>` — Inspects repository metadata.
- `github repo create <name> [--public|--private]` — Creates a repository via `gh repo create`.
- `github open` — Opens `https://github.com` in Google Chrome.
- `github disconnect` — Runs `gh auth logout` and sets OpenClone's `github` provider state to `DISCONNECTED`.
