# Prompt Execution

`PromptExecutionEngine.execute(prompt_text_or_id, variables=None, provider="local-deterministic", timeout_seconds=30.0, max_retries=1)` executes a registered template or ad-hoc prompt.

- **Injection Guard:** Blocks `UNSAFE_INJECTION_RE` signatures in inputs and variables.
- **Validation & Quality:** Runs `PromptEngine.evaluate_prompt_output()` and `PromptOptimizer.analyze()`.
- **Feedback:** `record_feedback(execution_id, rating, notes)` stores 1–5 ratings for continuous improvement.
