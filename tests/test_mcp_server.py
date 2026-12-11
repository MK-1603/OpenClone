"""Tests for OpenClone Model Context Protocol (MCP) Server."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

import sys
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from src.openclone.mcp.server import OpenCloneMCPServer, TOOLS, redact


class MCPServerTests(unittest.TestCase):
    def setUp(self):
        self.server = OpenCloneMCPServer(root=ROOT)

    def test_tools_list_count(self):
        self.assertEqual(len(TOOLS), 55)
        tool_names = [t["name"] for t in TOOLS]
        self.assertIn("openclone_get_status", tool_names)
        self.assertIn("openclone_search_knowledge", tool_names)
        self.assertIn("openclone_explain_concept", tool_names)
        self.assertIn("openclone_run_workflow", tool_names)
        self.assertIn("openclone_validate_project", tool_names)
        self.assertIn("openclone_get_guidance", tool_names)
        self.assertIn("openclone_list_capabilities", tool_names)
        self.assertIn("openclone_route_model", tool_names)
        self.assertIn("openclone_list_models", tool_names)
        self.assertIn("openclone_model_health", tool_names)
        self.assertIn("openclone_engineer_brand", tool_names)
        self.assertIn("openclone_validate_logo", tool_names)
        self.assertIn("openclone_workforce_status", tool_names)
        self.assertIn("openclone_discover_agents", tool_names)
        self.assertIn("openclone_get_agent_profile", tool_names)
        self.assertIn("openclone_assemble_team", tool_names)
        self.assertIn("openclone_classify_project", tool_names)
        self.assertIn("openclone_route_project", tool_names)
        self.assertIn("openclone_get_blueprint", tool_names)
        self.assertIn("openclone_project_intelligence_status", tool_names)
        self.assertIn("openclone_evaluate_technology", tool_names)
        self.assertIn("openclone_generate_package", tool_names)
        # EIS 4 MCP Tools (Milestone 4)
        self.assertIn("openclone_execute_methodology", tool_names)
        self.assertIn("openclone_list_methodologies", tool_names)
        self.assertIn("openclone_get_methodology_contract", tool_names)
        self.assertIn("openclone_sync_documentation", tool_names)
        # IIPD MCP Tools (Milestone 5)
        self.assertIn("openclone_evaluate_idea", tool_names)
        self.assertIn("openclone_synthesize_moats", tool_names)
        self.assertIn("openclone_prioritize_mvp_features", tool_names)
        self.assertIn("openclone_generate_validation_plan", tool_names)
        # Premium Bundle Tools (Milestone 6)
        self.assertIn("openclone_generate_project_bundle", tool_names)
        self.assertIn("openclone_generate_llm_audit_prompt", tool_names)
        # Engineering Intelligence Core & External Integrations (v2.0 Enhancement)
        self.assertIn("openclone_list_integrations", tool_names)
        self.assertIn("openclone_discover_capabilities", tool_names)
        self.assertIn("openclone_recommend_ml_model", tool_names)
        self.assertIn("openclone_explain_ml_algorithm", tool_names)
        self.assertIn("openclone_index_codebase", tool_names)
        self.assertIn("openclone_audit_ui_impeccable", tool_names)
        self.assertIn("openclone_generate_diagram", tool_names)
        self.assertIn("openclone_humanize_prose", tool_names)
        # Centralized UI Intelligence System Tools
        self.assertIn("openclone_list_ui_libraries", tool_names)
        self.assertIn("openclone_discover_ui_components", tool_names)
        self.assertIn("openclone_analyze_ui_component", tool_names)
        self.assertIn("openclone_preview_or_compare_ui", tool_names)
        self.assertIn("openclone_prepare_ui_integration", tool_names)
        self.assertIn("openclone_assist_ui_agent", tool_names)
        # Engineering Tools Registry & Antigravity Integration Bridge Tools
        self.assertIn("openclone_list_engineering_tools", tool_names)
        self.assertIn("openclone_check_antigravity_integrations", tool_names)
        self.assertIn("openclone_orchestrate_external_workflow", tool_names)

    def test_initialize_request(self):
        req = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}
        resp = self.server.handle_request(req)
        self.assertEqual(resp["jsonrpc"], "2.0")
        self.assertEqual(resp["id"], 1)
        self.assertIn("serverInfo", resp["result"])
        self.assertEqual(resp["result"]["serverInfo"]["name"], "openclone-mcp-server")

    def test_tools_list_request(self):
        req = {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
        resp = self.server.handle_request(req)
        self.assertEqual(len(resp["result"]["tools"]), 55)

    def test_get_status_tool(self):
        status = self.server.call_tool("openclone_get_status", {})
        self.assertEqual(status["product"], "OpenClone")
        self.assertEqual(status["standard"], "AISDF")
        expected_ver = (Path(__file__).resolve().parents[1] / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(status["version"], expected_ver)
        self.assertEqual(status["metrics"]["domains"], 31)
        self.assertEqual(status["metrics"]["engines"], 56)
        self.assertEqual(status["metrics"]["workflows"], 15)
        self.assertGreaterEqual(status["metrics"]["workforce_roles"], 72)

    def test_search_knowledge_tool(self):
        res = self.server.call_tool("openclone_search_knowledge", {"query": "architecture"})
        self.assertIn("results", res)
        self.assertGreater(len(res["results"]), 0)

    def test_explain_concept_tool(self):
        res = self.server.call_tool("openclone_explain_concept", {"concept_id": "E-020"})
        self.assertTrue(res["found"])
        self.assertIn("E-020", res["path"])

    def test_explain_unknown_concept(self):
        res = self.server.call_tool("openclone_explain_concept", {"concept_id": "NON_EXISTENT_XYZ_123"})
        self.assertFalse(res["found"])
        self.assertIn("error", res)

    def test_get_guidance_anti_slop(self):
        res = self.server.call_tool("openclone_get_guidance", {"topic": "anti_slop"})
        self.assertIn("path", res)
        self.assertIn("ANTI-AI-SLOP", res["path"])

    def test_get_guidance_morphism_styles(self):
        res = self.server.call_tool("openclone_get_guidance", {"topic": "morphism_styles"})
        self.assertIn("path", res)
        self.assertIn("USER-CHOICE-DESIGN-PATTERNS", res["path"])

    def test_list_capabilities_tool(self):
        res = self.server.call_tool("openclone_list_capabilities", {"filter": "all"})
        self.assertEqual(len(res["domains"]), 31)
        self.assertEqual(len(res["engines"]), 56)
        self.assertEqual(len(res["workflows"]), 15)
        self.assertGreaterEqual(len(res["workforce_roles"]), 72)
        self.assertIn("antigravity", res["adapters"])

    def test_eis_list_methodologies_tool(self):
        req = {
            "jsonrpc": "2.0",
            "id": 10,
            "method": "tools/call",
            "params": {"name": "openclone_list_methodologies", "arguments": {"category": "ALL"}},
        }
        resp = self.server.handle_request(req)
        self.assertNotIn("error", resp)
        res = json.loads(resp["result"]["content"][0]["text"])
        self.assertEqual(res["total_count"], 20)
        self.assertEqual(len(res["methodologies"]), 20)

    def test_eis_get_methodology_contract_tool(self):
        req = {
            "jsonrpc": "2.0",
            "id": 11,
            "method": "tools/call",
            "params": {"name": "openclone_get_methodology_contract", "arguments": {"methodology_id": "DATABASE_DESIGN"}},
        }
        resp = self.server.handle_request(req)
        self.assertNotIn("error", resp)
        contract = json.loads(resp["result"]["content"][0]["text"])
        self.assertEqual(contract["methodology_id"], "DATABASE_DESIGN")
        self.assertEqual(contract["domain_lead"], "lead-database")

    def test_eis_execute_methodology_tool(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmpdir:
            req = {
                "jsonrpc": "2.0",
                "id": 12,
                "method": "tools/call",
                "params": {
                    "name": "openclone_execute_methodology",
                    "arguments": {
                        "methodology_id": "PRD_CREATION",
                        "project_name": "MCP-Test-App",
                        "workspace_root": tmpdir,
                    },
                },
            }
            resp = self.server.handle_request(req)
            self.assertNotIn("error", resp)
            result = json.loads(resp["result"]["content"][0]["text"])
            self.assertTrue(result["success"])
            self.assertEqual(result["methodology_id"], "PRD_CREATION")
            self.assertTrue((Path(tmpdir) / "docs" / "PRD.md").is_file() or (Path(tmpdir) / "PRD.md").is_file())

    def test_eis_sync_documentation_tool(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create a sample PRD
            (Path(tmpdir) / "PRD.md").write_text("# PRD: Sample\n\n## 1. Scope\nTest scope\n\n## 2. Functional Requirements\n- FR-001: User registration\n", encoding="utf-8")
            req = {
                "jsonrpc": "2.0",
                "id": 13,
                "method": "tools/call",
                "params": {
                    "name": "openclone_sync_documentation",
                    "arguments": {"workspace_root": tmpdir},
                },
            }
            resp = self.server.handle_request(req)
            self.assertNotIn("error", resp)
            data = json.loads(resp["result"]["content"][0]["text"])
            self.assertIn("documents_evaluated", data)
            self.assertIn("traceability", data)

    def test_invalid_tool_error(self):
        req = {
            "jsonrpc": "2.0",
            "id": 99,
            "method": "tools/call",
            "params": {"name": "invalid_tool", "arguments": {}},
        }
        resp = self.server.handle_request(req)
        self.assertIn("error", resp)
        self.assertEqual(resp["error"]["code"], -32601)

    def test_missing_argument_error(self):
        req = {
            "jsonrpc": "2.0",
            "id": 100,
            "method": "tools/call",
            "params": {"name": "openclone_explain_concept", "arguments": {}},
        }
        resp = self.server.handle_request(req)
        self.assertIn("error", resp)
        self.assertEqual(resp["error"]["code"], -32602)

    def test_list_integrations_tool(self):
        res = self.server.call_tool("openclone_list_integrations", {})
        self.assertIn("total_integrations", res)
        self.assertGreaterEqual(res["total_integrations"], 10)
        integ_ids = [i["integration_id"] for i in res["integrations"]]
        self.assertIn("ponytail", integ_ids)
        self.assertIn("hallmark", integ_ids)
        self.assertIn("impeccable", integ_ids)
        self.assertIn("last30days", integ_ids)
        self.assertIn("scrapling", integ_ids)

    def test_discover_capabilities_tool(self):
        res = self.server.call_tool("openclone_discover_capabilities", {"user_intent": "Build high-craft e-commerce frontend with accessible typography"})
        self.assertIn("identified_sectors", res)
        self.assertIn("selected_skills", res)
        self.assertIn("selected_agents", res)
        self.assertGreater(len(res["selected_skills"]), 0)

    def test_recommend_ml_model_tool(self):
        res = self.server.call_tool("openclone_recommend_ml_model", {
            "task_type": "binary_classification",
            "dataset_sample_count": 50000,
            "feature_dimension_count": 40,
            "data_distribution": "tabular_dense",
        })
        self.assertIn("recommended_algorithm", res)
        self.assertIn(res["recommended_algorithm"], ["xgboost", "random_forest", "gradient_boosting", "logistic_regression"])

    def test_explain_ml_algorithm_tool(self):
        res = self.server.call_tool("openclone_explain_ml_algorithm", {"algorithm_id": "linear_regression"})
        self.assertEqual(res["name"], "Linear Regression")
        self.assertIn("mathematical_foundation", res)
        self.assertIn("complexity", res)

    def test_index_codebase_tool(self):
        res = self.server.call_tool("openclone_index_codebase", {"query": "server"})
        self.assertIn("indexing_summary", res)
        self.assertIn("status", res["indexing_summary"])

    def test_audit_ui_impeccable_tool(self):
        markup = '<div class="p-[13px] bg-zinc-900 text-zinc-600">Sample</div>'
        res = self.server.call_tool("openclone_audit_ui_impeccable", {"content": markup, "target_name": "TestCard"})
        self.assertIn("grid_compliance_pct", res)
        self.assertIn("grade", res)
        self.assertFalse(res["wcag_contrast_pass"])

    def test_generate_diagram_tool(self):
        res = self.server.call_tool("openclone_generate_diagram", {
            "title": "System Topology",
            "diagram_type": "architecture",
            "entities": [{"id": "gw", "label": "API Gateway", "technology": "FastAPI"}],
            "connections": [{"source_id": "gw", "target_id": "gw", "label": "loopback"}],
        })
        self.assertIn("mermaid_code", res)
        self.assertIn("flowchart", res["mermaid_code"])

    def test_humanize_prose_tool(self):
        text = "In today's fast-paced digital world, it is crucial to delve into this paradigm shift."
        res = self.server.call_tool("openclone_humanize_prose", {"text": text})
        self.assertIn("readability_grade", res)
        self.assertIn("humanized_prose", res)
        self.assertNotIn("delve into", res["humanized_prose"])

    def test_ui_intelligence_mcp_tools(self):
        libs = self.server.call_tool("openclone_list_ui_libraries", {"framework": "react"})
        self.assertEqual(libs["total_libraries"], 4)

        discovered = self.server.call_tool("openclone_discover_ui_components", {"query": "hero", "framework": "nextjs"})
        self.assertGreater(discovered["count"], 0)

        analysis = self.server.call_tool("openclone_analyze_ui_component", {"component_id": "uiverse-tactile-obsidian-btn"})
        self.assertTrue(analysis["approved_for_integration"])

        comparison = self.server.call_tool("openclone_preview_or_compare_ui", {
            "compare_ids": ["uilora-kinetic-hero", "uiverse-tactile-obsidian-btn"]
        })
        self.assertEqual(comparison["compared_count"], 2)

        plan = self.server.call_tool("openclone_prepare_ui_integration", {"component_id": "forgeui-org-orders-table"})
        self.assertTrue(plan["requires_approval"])
        self.assertTrue(plan["security_cleared"])

        assist = self.server.call_tool("openclone_assist_ui_agent", {
            "agent_role": "uiux_designer",
            "query": "hero",
        })
        self.assertIn("design_brief", assist)

    def test_engineering_tools_and_antigravity_bridge_mcp_tools(self):
        tools_res = self.server.call_tool("openclone_list_engineering_tools", {})
        self.assertGreaterEqual(tools_res["total_tools"], 18)
        self.assertEqual(tools_res["duplicates_detected"], 0)
        self.assertIn("Browser Testing", tools_res["workflow_matrix"])

        health_res = self.server.call_tool("openclone_check_antigravity_integrations", {})
        self.assertIn("integrations", health_res)
        self.assertEqual(set(health_res["integrations"].keys()), {"coderabbit", "ralph-loop", "context7", "conductor", "mobbin"})

        flow_res = self.server.call_tool("openclone_orchestrate_external_workflow", {
            "request_text": "Create a simple responsive profile card.",
            "target_framework": "react",
        })
        self.assertEqual(flow_res["task_kind"], "ui")
        self.assertEqual(flow_res["overall_status"], "COMPLETED")

    def test_redaction(self):
        sensitive = "secret_key = super_secret_12345"
        redacted = redact(sensitive)
        self.assertNotIn("super_secret_12345", redacted)
        self.assertIn("[REDACTED]", redacted)


if __name__ == "__main__":
    unittest.main()
