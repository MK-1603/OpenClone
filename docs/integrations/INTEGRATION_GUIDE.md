# Integration Guide & Conflict Management

## Using the Orchestrated Workflow
Invoke via Python (`IntegrationWorkflowOrchestrator.execute_combined_workflow`) or MCP (`openclone_orchestrate_external_workflow`, `openclone_check_antigravity_integrations`, `openclone_list_engineering_tools`).

## System-of-Record Boundaries (Anti-Duplication)

| Integration | Existing OpenClone Capability | System-of-Record Rule |
|---|---|---|
| **CodeRabbit** | OpenClone code review & security agents | CodeRabbit performs PR/external review; OpenClone Independent Verifier retains local acceptance authority |
| **Ralph Loop** | `openclone.autonomous.engine` | Ralph Loop controls bounded turn iteration (`maxIterations`); OpenClone owns plan digests & file write guards |
| **Conductor** | `DesignLifecycleOrchestrator` & task DAG | Conductor tracks SDD interactive plans; OpenClone executes dependency-sorted verification gates |
| **Context7** | `Last30DaysEngine` / `ScraplingWebEngine` | Context7 serves versioned SDK docs; Scrapling handles permitted web extraction |
| **Mobbin** | `UIIntelligenceSystem` (`uiux.ecosystem`) | Mobbin serves app screenshots when plan-authorized; OpenClone UI Intelligence serves component code/audits & fallback |
