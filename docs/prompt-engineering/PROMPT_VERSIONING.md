# Prompt Versioning

Every `PromptRegistry.register(tpl)` call stores an immutable snapshot keyed by `(prompt_id, version)` and appends an audit entry to history.

- `get_version_history(prompt_id)` — lists all recorded versions.
- `compare_versions(prompt_id, v1, v2)` — returns field-level diffs (`changed_fields`, `diffs`).
- `rollback(prompt_id, version)` — restores a prior version as active and logs a `rollback` event.
- CLI: `openclone prompt history`, `openclone prompt compare <id> <v1> <v2>`, `openclone prompt rollback <id> <version>`.
