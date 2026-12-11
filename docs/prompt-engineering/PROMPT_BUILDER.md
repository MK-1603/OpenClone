# Prompt Builder

`PromptBuilder` constructs structured `PromptTemplate` instances from an engineering objective and workspace context.

- Automatically queries `EngineeringIntelligenceService.classify_and_route(objective)` to populate `compatible_agents` and `required_skills`.
- Enforces `PromptEngine.UNSAFE_INJECTION_RE` safety checks before constructing prompts.
- Reports `missing_info` when `objective` or `context` is empty.
- Optionally registers the generated template when `register=True` (used by `openclone prompt create`).
