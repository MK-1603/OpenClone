# External Integrations Compatibility & Conflict Matrix

| Integration | Type | Version | Skills / Agents | MCP / Hook Surface | OpenClone Status | Fallback Behavior |
|---|---|---|---|---|---|---|
| **CodeRabbit** | Antigravity Plugin + MCP | `1.4.0` | `coderabbit-{review,autofix,config,secure}` | `https://mcp.coderabbit.ai/` (OAuth OK) | `OPERATIONAL` | OpenClone Verifier static checks |
| **Ralph Loop** | Antigravity Plugin | `1.0.0` | `ralph-loop` | `hooks/ralph-stop.sh` + state JSON | `OPERATIONAL` | Deterministic iteration cap |
| **Context7** | Antigravity MCP | `mcp-live` | — | `resolve-library-id`, `query-docs` | `OPERATIONAL` | Local `framework/skills/` & docs |
| **Conductor** | Antigravity Plugin | `0.3.0` | 6 `conductor-*` skills | Workspace `conductor/` artifacts | `OPERATIONAL` | OpenClone Planning Engine |
| **Mobbin** | Antigravity Plugin + MCP | `1.5.0` | `best-practices`, `search`, `plain-writing` | `https://api.mobbin.com/mcp` | `DEGRADED` *(paid plan req.)* | OpenClone `UIIntelligenceSystem` |

See also host adapters in [compatibility-matrix.md](compatibility-matrix.md).
