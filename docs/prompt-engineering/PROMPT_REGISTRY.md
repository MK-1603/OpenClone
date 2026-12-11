# Prompt Registry

`PromptRegistry` is a thread-safe, versioned registry seeded with default templates (`prompt-engineering-task`, `prompt-ml-experiment`, `prompt-security-audit`) and 22 engineering categories (`DEFAULT_PROMPT_CATEGORIES`).

## Key Methods
- `register(tpl)` — validates schema and stores a versioned snapshot.
- `register_category(name, description)` — adds custom engineering categories.
- `get(prompt_id, version=None)` — retrieves latest or specific version.
- `search(query="", domain=None, category=None)` — filters templates.
- `list_all()` / `list_categories()` — enumerates templates and categories.
