# Tool Integration Reference & 10-Stage Workflow Matrix

All engineering tools share a single schema inside `ToolRegistry` ([`tool_registry.py`](../../src/openclone/intelligence/tool_registry.py)) so documentation and runtime discovery stay synchronized without duplicating metadata.

## Standardized Metadata Fields

Every registered `ToolDescriptor` tracks:
`tool_id`, `name`, `category`, `description`, `responsibilities`, `capabilities`, `install_instructions`, `configuration`, `dependencies`, `required_permissions`, `documentation_reference`, `maintenance_status`, `integration_status`, and `workflow_stages`.

## 10-Stage Engineering Workflow Matrix

| Workflow Stage | Participating Engineering Tools & Integrations |
|---|---|
| **1. Research** | `tool-context7`, `tool-21st-dev`, `tool-mobbin` *(if paid plan)*, `tool-gsd-core`, `tool-scrapling-crawler` |
| **2. Requirements** | `tool-conductor`, `tool-gsd-core`, OpenClone IIPD (Sets A–D) |
| **3. Architecture** | `tool-gsd-core`, `tool-context7`, `tool-graphify-engine`, `tool-mermaid-cli`, `tool-mobbin` |
| **4. Planning** | `tool-conductor`, `tool-gsd-core`, OpenClone Approval Gates |
| **5. Implementation** | `tool-antigravity`, `tool-roo-code`, `tool-ponytail`, `tool-21st-dev`, `tool-shadcn-mcp`, `tool-context7`, `tool-ralph-loop` |
| **6. Documentation** | `tool-context7`, `tool-mermaid-cli`, OpenClone Humanizer |
| **7. Browser Testing** | `tool-chrome-devtools-mcp`, `tool-playwright-cli` |
| **8. Code Review** | `tool-coderabbit`, `tool-ponytail`, `tool-conductor`, `tool-graphify-engine` |
| **9. Validation** | `tool-python` (`pytest`), `tool-ralph-loop`, `tool-gsd-core`, `tool-chrome-devtools-mcp`, `tool-playwright-cli` |
| **10. Deployment** | `tool-git`, `tool-openclone-mcp`, OpenClone Approval-Bound DevOps Adapters |
