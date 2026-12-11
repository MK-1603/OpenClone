# Integration Gap Analysis

| Target | Pre-Upgrade State | Identified Gap | Implemented Resolution |
|---|---|---|---|
| **CodeRabbit** | Plugin installed externally | Not registered or wired to OpenClone fallback review | Added `CodeRabbitBridge` + `coderabbit` registry entry + fallback gate |
| **Ralph Loop** | Plugin Stop hook only | No bounded programmatic loop controller inside OpenClone | Added `RalphLoopBridge.run_bounded_loop()` with `maxIterations` & `<promise>` gate |
| **Context7** | Lazy MCP server only | No structured resolution-then-docs bridge or fallback | Added `Context7Bridge.retrieve_docs()` enforcing 3-call budget & local fallback |
| **Conductor** | Standalone plugin skills | Track state disconnected from OpenClone orchestrator | Added `ConductorBridge.create_or_advance_track()` mapped to OpenClone workflow |
| **Mobbin** | Plugin installed externally | Paid-plan errors not cleanly handled or fallen back | Added `MobbinBridge.research_patterns()` falling back to `UIIntelligenceSystem` |
| **Engineering Tools Docs** | No `docs/engineering-tools/` | Tools scattered across configs | Created 8-file suite + unified `ToolRegistry` metadata |
