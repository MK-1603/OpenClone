# Prompt Evaluation

`PromptEngine.evaluate_prompt_quality(prompt_text)` scores prompts across 10 engineering dimensions (`0.0–1.0`):

`clarity`, `objective_defined`, `context_provided`, `constraints_present`, `safety_compliance`, `verification_criteria`, `output_format`, `modularity`, `deterministic_language`, and `actionability`.

`PromptEngine.evaluate_prompt_output(rendered)` verifies non-empty output and zero unresolved `{placeholder}` tokens.
