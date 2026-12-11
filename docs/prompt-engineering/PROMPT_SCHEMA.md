# Prompt Schema (`PromptTemplate`)

`PromptTemplate` defines the canonical prompt structure:

- `prompt_id` (`str`): Unique identifier.
- `name` (`str`): Human-readable template name.
- `template` (`str`): Prompt body with optional `{variable}` placeholders.
- `domain` (`str`): Primary domain (e.g., `engineering`, `ai_ml`, `security`).
- `version` (`str`): Semantic version (default `"1.0.0"`).
- `required_variables` (`List[str]`): Variables required by `PromptEngine.render()`.
- `evaluation_criteria` (`List[str]`): Output validation criteria.
- `description`, `task_category`, `objective`, `context`, `constraints`, `instructions`, `expected_output`, `compatible_agents`, `required_skills`, `status`, `metadata`.

Validate any template with `PromptRegistry.validate_schema(tpl)` or `openclone prompt validate <prompt_id>`.
