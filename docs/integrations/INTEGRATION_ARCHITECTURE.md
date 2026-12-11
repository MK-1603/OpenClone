# Integration Architecture (OpenClone v2.1 Compatibility Upgrade)

```mermaid
flowchart TD
    Req["User Engineering Request"] --> Orch["IntegrationWorkflowOrchestrator"]
    Orch -->|"Requirements / Plan"| Cond["ConductorBridge"]
    Orch -->|"Library Docs"| C7["Context7Bridge (resolve -> query)"]
    Orch -->|"UI Tasks Only"| Mob["MobbinBridge (fallback: UIIntelligenceSystem)"]
    Orch --> OC["OpenClone Core Engineering"]
    OC --> Ralph["RalphLoopBridge (maxIterations + promise gate)"]
    Ralph --> CR["CodeRabbitBridge (fallback: Verifier)"]
    CR --> Val["OpenClone Validation Gate"]
```

Implementation lives cleanly in [`integrations_bridge/`](../../src/openclone/intelligence/integrations_bridge/__init__.py) and registers inside [`IntegrationRegistry`](../../src/openclone/intelligence/integration_registry.py) and [`ToolRegistry`](../../src/openclone/intelligence/tool_registry.py).
