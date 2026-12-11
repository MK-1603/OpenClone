# OpenClone 1.0.0 — Team Access & Workspace Boundaries

OpenClone operates as a **local governed control plane** on each user's workstation:
- User configuration and credentials are stored per-OS-user in `%APPDATA%\OpenClone` / `%LOCALAPPDATA%\OpenClone` (never inside shared installation directories).
- Workspace operations are bounded to the explicit `--workspace` / `--project` root.
- **Honest Scope Note:** OpenClone 1.0.0 does **not** run a multi-tenant remote server with cross-user database isolation; multi-user separation relies on OS user profiles and filesystem permissions.
