# OpenClone 1.0.0 — Security Guide

Although OpenClone is 100% open source, runtime credentials and user data are strictly protected:
- **Secret Redaction & Scanning:** `tools/scan_secrets.py --mode tracked` scans tracked files (`5,743` files, 0 secrets).
- **RBAC & Firewall:** `src/openclone/security/` enforces role-based permission checks and prompt-injection guards (`openclone doctor` verifies `auth.rbac` and `sec.guards`).
- **Environment Protection:** `.env` is gitignored; `.env.example` provides safe placeholders only.
