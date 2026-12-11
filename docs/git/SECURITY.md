# Git Agent Security

- Redacts URL credentials, tokens, and API keys from all Git command outputs (`redact_git_output`).
- Never auto-stages `.env` or secret files.
- Enforces `approved=True` before branch deletion, commit creation, push, or tag creation.
- Never force-pushes by default or rewrites history silently.
