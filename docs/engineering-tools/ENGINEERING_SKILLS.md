# Engineering Skills & Methodology Discipline

OpenClone coordinates internal skills (`skills/`, `framework/skills/`) with Antigravity user skills without duplicate execution engines.

## Core Integrated Skill Suites

| Skill / Tool | Tool ID | Category | Primary Role in OpenClone |
|---|---|---|---|
| **GSD Core** | `tool-gsd-core` | Planning & QA | Structured phases (`gsd-plan-phase`, `gsd-execute-phase`, `gsd-verify-work`, `gsd-code-review`) |
| **Ponytail** | `tool-ponytail` | Code Quality | Minimal code diffs (`ponytail-audit`, `ponytail-debt`, `ponytail-review`) + [`ponytail_adapter.py`](../../src/openclone/skills/ponytail_adapter.py) |
| **Taste Skill** | `skill-taste-intelligence` | UI/UX Craft | Anti-AI-slop rules & design tokens ([`SKILL.md`](../../skills/taste-skill/SKILL.md)) |
| **Conductor** | `tool-conductor` | Workflow Orchestration | Spec-Driven Development (`conductor-setup`, `conductor-new-track`, `conductor-implement`) |
| **Ralph Loop** | `tool-ralph-loop` | Iterative Execution | Bounded Stop-hook iteration cycles terminating on `<promise>...</promise>` or `maxIterations` |

## Anti-Duplication Principle

- OpenClone's `SkillRegistry` ([`skill_registry.py`](../../src/openclone/intelligence/skill_registry.py)) validates duplicate skill names (`detect_duplicates()`) and enforces precondition/postcondition execution contracts.
