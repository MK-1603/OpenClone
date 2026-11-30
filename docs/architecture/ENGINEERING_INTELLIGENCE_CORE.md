# OpenClone Universal Engineering Intelligence Core Architecture

The **Engineering Intelligence Core** is the central orchestration and capability routing layer of the OpenClone / OpenKryvex framework. It provides unified, deterministic interfaces for capability discovery, tool registration, specialized agent delegation, and external repository integrations.

```mermaid
flowchart TD
    UserReq["User Engineering Request"] --> Discovery["Capability Discovery Engine"]
    
    subgraph Core ["Universal Engineering Intelligence Core"]
        Discovery --> SkillReg["SkillRegistry (Intent-Based & Contracts)"]
        Discovery --> ToolReg["ToolRegistry (Health & Sandboxing)"]
        Discovery --> AgentReg["AgentRegistry (20 Departments & Lifecycle)"]
        Discovery --> IntegReg["IntegrationRegistry (10 Upstream Repositories)"]
    end
    
    subgraph Subsystems ["Specialized Intelligence Subsystems"]
        SkillReg --> DIEE["DIEE & UI/UX Anti-Slop (Hallmark / Impeccable / Taste)"]
        ToolReg --> AST["Graphify AST Knowledge Graph"]
        AgentReg --> Depts["20 Formal Engineering Departments"]
        IntegReg --> MLInt["20-Algorithm ML & Model Selection Engine"]
    end
    
    Subsystems --> Verification["Independent Goldfish Verification Gate"]
```

---

## 1. Core Registries

### 1.1 SkillRegistry
- **Intent Discovery**: Matches developer requests against keywords, negative triggers, and preconditions with intent relevance scoring `[0.0 - 1.0]`.
- **Execution Contracts**: Validates `required_inputs`, `preconditions`, `postconditions`, and timeout budgets before dispatch.
- **Duplicate & Conflict Detection**: Prevents overlapping or conflicting skills from co-activating.
- **Lifecycle & On-Demand Loading**: 6-tier maturity tracking (`L0_DISCOVERED` to `L5_VERIFIED`).

### 1.2 ToolRegistry
- **External Lifecycle**: Manages registration, installation commands, dependency verification, and periodic health checks (`check_health()`).
- **Permission Boundaries**: Enforces explicit required permissions (`read_workspace`, `network_http_get`, `sandbox_process`).

### 1.3 AgentRegistry
- **Specialized Workforce**: Registers specialized engineering agents across 4 tiers (`orchestrator`, `specialist`, `verifier`, `auditor`).
- **Delegation Lifecycle**: Tracks states (`IDLE`, `ASSIGNED`, `EXECUTING`, `COMPLETED`, `FAILED`).

### 1.4 IntegrationRegistry
Unified registry governing the 10 external repository integrations with explicit status tracking (`DISCOVERED`, `REVIEW_REQUIRED`, `INSTALLABLE`, `INSTALLED`, `CONFIGURED`, `VALIDATED`, `READY`, `DISABLED`, `FAILED`).

| Integration ID | Name | Upstream Repository | Category | Integration Method |
| :--- | :--- | :--- | :--- | :--- |
| `ponytail` | Ponytail Code Discipline | `DietrichGebert/ponytail` | Code Engineering | Agent Skill / Python Adapter |
| `hallmark` | Hallmark Anti-Slop Frontend | `Nutlope/hallmark` | Frontend Engineering | Agent Skill / Presets |
| `last30days` | Last30Days Research | `mvanhorn/last30days-skill` | Research Intelligence | Agent Skill / Grounding |
| `humanizer` | Humanizer Documentation | `blader/humanizer` | Documentation Intelligence | Internal Module |
| `impeccable` | Impeccable UI/UX Auditor | `pbakaus/impeccable` | UI/UX Engineering | Agent Skill / CSS Audit |
| `rea` | REA Reverse Engineering | `morluto/rea` | Reverse Engineering | CLI / Sandbox Adapter |
| `graphify` | Graphify Codebase Graph | `Graphify-Labs/graphify` | Codebase Intelligence | Internal AST Engine |
| `taste-skill` | Taste Skill Design Tokens | `senlindesign/taste-skill` | Design Intelligence | Design Tokens / Springs |
| `scrapling` | Scrapling Web Intelligence | `D4Vinci/Scrapling` | Web Intelligence | Python Package / Sandbox |
| `diagram-design`| Diagram Design Engine | `cathrynlavery/diagram-design`| Visual Engineering | Internal Diagram Renderer |

---

## 2. Selective Capability Discovery
The `CapabilityDiscoveryEngine` ensures that only relevant capabilities, tools, and agents are activated for a specific task. For example, a frontend task will selectively activate `hallmark`, `impeccable`, and `taste-skill` without spinning up reverse-engineering or machine-learning engines.
