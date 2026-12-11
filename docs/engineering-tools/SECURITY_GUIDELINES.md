# Engineering Tools Security Guidelines

1. **Zero Secret Exposure:** Never hardcode, print, log, or commit API keys, OAuth tokens, passwords, or `.env` values. Use host secret managers or environment references (`${VAR}`). Redact sensitive strings via `redact_sensitive_text()` ([`models.py`](../../src/openclone/intelligence/integrations_bridge/models.py)).
2. **Validate Before Executing:** Inspect package manifests, CLI commands, and external MCP schemas before execution. Never auto-run uninspected remote installers (`curl ... | bash`).
3. **Preserve User Configuration:** Do not overwrite user-level `~/.gemini/` configs, API credentials, or unrelated host files.
4. **Honest Status Verification:** Never mark unauthenticated (`DEGRADED`) or absent (`DISCOVERED`) tools as `OPERATIONAL` without passing live checks.
5. **Human Approval Gates:** Require explicit human approval (or cryptographic `approval_digest`) prior to package installations, destructive file edits, or deployments.
6. **Least Privilege & Containment:** Keep workspace file mutations bounded strictly inside the authorized project root.
