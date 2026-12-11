# OpenClone 1.0.0 — Repair Guide

- Run `openclone install verify` to inspect worker contracts, worker registry, and templates.
- Run `openclone install repair` or `openclone doctor --fix` to repair user data directories (`%APPDATA%\OpenClone`, `%LOCALAPPDATA%\OpenClone`) and configuration without overwriting secrets or user data.
- If application-managed executables are damaged, re-run `OpenClone-Setup-x64.exe` over the existing installation directory.
