# Prompt Optimization

`PromptOptimizer.analyze(prompt_text)` audits prompts for:
1. Ambiguous terminology (`maybe`, `somehow`, `stuff`, `etc`, etc.)
2. Missing workspace/system context
3. Missing expected output format
4. Missing engineering constraints
5. Contradictory instructions

It produces a transparent `score_breakdown` (`clarity`, `specificity`, `context_completeness`, `constraint_coverage`, `output_definition`, `verification`), an `overall_score` (`0–100`), actionable `issues`/`suggestions`, and an `optimized_prompt`.
