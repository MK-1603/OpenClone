# Prompt Architecture

```
CLI (`openclone prompt ...`) / Agent Execution (`openclone agent execute`)
   │
   ├──► PromptBuilder ──► EngineeringIntelligenceService (agents, roles, skills)
   ├──► PromptRegistry (thread-safe versioned store + 22 extensible categories)
   ├──► PromptOptimizer (ambiguity, missing context, contradiction, weighted score)
   └──► PromptExecutionEngine (injection guard, provider adapter, validation, feedback)
```

All components reside in `src/openclone/intelligence/prompt_engine.py` and preserve backward compatibility with `PromptEngine` and `PromptTemplate`.
