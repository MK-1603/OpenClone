"""Phase 8 Integration Tests for Antigravity Integrations Bridge & Engineering Tool Registry."""
import json
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from openclone.intelligence.core import EngineeringIntelligenceCore
from openclone.intelligence.tool_registry import ToolCategory, ToolRegistry
from openclone.intelligence.integration_registry import IntegrationRegistry, IntegrationStatus
from openclone.intelligence.integrations_bridge import (
    BridgeStatus,
    CodeRabbitBridge,
    ConductorBridge,
    Context7Bridge,
    IntegrationWorkflowOrchestrator,
    MobbinBridge,
    RalphLoopBridge,
    WorkflowTaskKind,
    redact_sensitive_text,
)


class TestAntigravityIntegrationsAndToolsRegistry(unittest.TestCase):
    """Covers Tests 1-6 from Integration Upgrade v2.1 plus Engineering Tool Registry checks."""

    def test_1_coderabbit_discovery_review_and_fallback(self):
        cr = CodeRabbitBridge()
        health = cr.health_check(mcp_connected=True)
        self.assertEqual(health.integration_id, "coderabbit")
        self.assertIn(health.status, (BridgeStatus.OPERATIONAL, BridgeStatus.NOT_AVAILABLE))

        # Live caller simulation returning verified findings
        ok_res = cr.review_diff(
            "const x = 1;",
            target_name="Card.tsx",
            external_reviewer=lambda code: {"findings": [{"severity": "LOW", "message": "Prefer explicit type."}]},
        )
        self.assertEqual(ok_res["provider"], "coderabbit")
        self.assertFalse(ok_res["fallback_used"])
        self.assertEqual(len(ok_res["findings"]), 1)

        # Fallback when CodeRabbit caller unavailable + catches unsafe eval
        fb_res = cr.review_diff("eval('unsafe');", target_name="Unsafe.tsx", external_reviewer=None)
        self.assertTrue(fb_res["fallback_used"])
        self.assertEqual(fb_res["status"], "FALLBACK_COMPLETED")
        self.assertGreater(len(fb_res["findings"]), 0)

    def test_2_ralph_loop_bounded_iterations_and_stop_conditions(self):
        ralph = RalphLoopBridge()
        health = ralph.health_check()
        self.assertIn(health.status, (BridgeStatus.OPERATIONAL, BridgeStatus.CONFIGURED))

        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = Path(tmpdir) / "loop.json"
            # Converges on iteration 2 with completion promise
            res_done = ralph.run_bounded_loop(
                step_fn=lambda i: {"passed": i >= 2, "output": "<promise>DONE</promise>" if i >= 2 else "fixing"},
                max_iterations=5,
                completion_promise="DONE",
                state_file=state_path,
            )
            self.assertEqual(res_done["status"], "completed")
            self.assertEqual(res_done["iterations_executed"], 2)
            self.assertFalse(json.loads(state_path.read_text(encoding="utf-8"))["active"])

            # Never loops forever on failing step
            res_capped = ralph.run_bounded_loop(
                step_fn=lambda i: {"passed": False, "output": "still failing"},
                max_iterations=3,
                completion_promise="DONE",
            )
            self.assertEqual(res_capped["status"], "max_iterations")
            self.assertEqual(res_capped["iterations_executed"], 3)

    def test_3_context7_resolution_docs_and_unavailable_fallback(self):
        c7 = Context7Bridge()
        res_ok = c7.retrieve_docs(
            library_name="React",
            topic_query="functional component props",
            resolver_fn=lambda lib, q: "/reactjs/react.dev",
            docs_fn=lambda lid, q: "Use an interface for MyButtonProps with TypeScript.",
        )
        self.assertEqual(res_ok["provider"], "context7")
        self.assertEqual(res_ok["library_id"], "/reactjs/react.dev")
        self.assertFalse(res_ok["fallback_used"])

        # Fallback when offline/invalid
        res_fb = c7.retrieve_docs(library_name="React", topic_query="props", resolver_fn=None, docs_fn=None)
        self.assertTrue(res_fb["fallback_used"])
        self.assertEqual(res_fb["status"], "FALLBACK_LOCAL_SPECS")

    def test_4_conductor_track_transitions_and_failure_reporting(self):
        cond = ConductorBridge()
        with self.assertRaises(ValueError):
            cond.create_or_advance_track(track_id="empty", tasks=[])

        with tempfile.TemporaryDirectory() as tmpdir:
            ws = Path(tmpdir)
            res = cond.create_or_advance_track(
                track_id="profile-card",
                tasks=["Analyze tokens", "Build card", "Verify a11y"],
                workspace_root=ws,
            )
            self.assertEqual(res["status"], "COMPLETED")
            self.assertEqual(len(res["tasks"]), 3)
            self.assertTrue((ws / "conductor" / "tracks" / "profile-card.json").is_file())

    def test_5_mobbin_paid_plan_fallback_to_ui_intelligence(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            plugins_dir = Path(tmpdir)
            # Without plugin directory on CI runner -> NOT_AVAILABLE
            mob_missing = MobbinBridge(plugins_root=plugins_dir)
            self.assertEqual(mob_missing.health_check(plan_authorized=False).status, BridgeStatus.NOT_AVAILABLE)

            # With plugin manifest present but unpaid/unauthorized -> DEGRADED
            mob_manifest = plugins_dir / "mobbin" / ".claude-plugin" / "plugin.json"
            mob_manifest.parent.mkdir(parents=True, exist_ok=True)
            mob_manifest.write_text(json.dumps({"name": "mobbin", "version": "1.5.0"}), encoding="utf-8")

            mob = MobbinBridge(plugins_root=plugins_dir)
            health_deg = mob.health_check(plan_authorized=False, plan_error="Mobbin MCP requires a paid plan.")
            self.assertEqual(health_deg.status, BridgeStatus.DEGRADED)

            fb = mob.research_patterns("hero", mobbin_caller=None)
            self.assertTrue(fb["fallback_used"])
            self.assertEqual(fb["provider"], "openclone_ui_intelligence_fallback")
            self.assertGreater(len(fb["references"]), 0)

    def test_6_combined_workflow_conditional_routing_and_secret_redaction(self):
        orch = IntegrationWorkflowOrchestrator()

        # Backend task skips Mobbin cleanly
        backend_kind = orch.classify_task("Build a FastAPI Postgres auth service endpoint")
        self.assertEqual(backend_kind, WorkflowTaskKind.BACKEND)
        self.assertNotIn("mobbin", orch.TASK_ROUTING_MAP[backend_kind])

        # UI task runs full controlled sample flow: "Create a simple responsive profile card."
        flow = orch.execute_combined_workflow(
            request_text="Create a simple responsive profile card.",
            target_framework="react",
            context7_resolver=lambda l, q: "/reactjs/react.dev",
            context7_docs=lambda lid, q: "TypeScript React functional component interface example.",
            coderabbit_caller=lambda code: {"findings": []},
        )
        self.assertEqual(flow["task_kind"], "ui")
        self.assertEqual(flow["overall_status"], "COMPLETED")
        self.assertEqual(
            flow["conditional_route"],
            ["conductor", "context7", "mobbin", "openclone", "ralph-loop", "coderabbit", "openclone-validation"],
        )
        stages = [h["stage_name"] for h in flow["handoffs"]]
        self.assertIn("Planning", stages)
        self.assertIn("Documentation Lookup", stages)
        self.assertIn("UI Research", stages)
        self.assertIn("OpenClone Engineering", stages)
        self.assertIn("Iterative Verification", stages)
        self.assertIn("Code Review", stages)
        self.assertIn("OpenClone Validation", stages)

        # Verify secret redaction
        self.assertNotIn("sk-secret1234567890", redact_sensitive_text("token = sk-secret1234567890"))

    def test_engineering_tool_registry_and_workflow_matrix(self):
        reg = ToolRegistry()
        self.assertEqual(len(reg.detect_duplicates()), 0)

        expected_tools = [
            "tool-gsd-core",
            "tool-antigravity",
            "tool-roo-code",
            "tool-ponytail",
            "tool-chrome-devtools-mcp",
            "tool-playwright-cli",
            "tool-21st-dev",
            "tool-context7",
            "tool-shadcn-mcp",
            "tool-coderabbit",
            "tool-ralph-loop",
            "tool-conductor",
            "tool-mobbin",
        ]
        for tid in expected_tools:
            t = reg.get(tid)
            self.assertIsNotNone(t, f"Missing tool registration: {tid}")
            self.assertTrue(len(t.responsibilities) > 0)
            self.assertTrue(len(t.capabilities) > 0)
            self.assertTrue(t.documentation_reference != "")

        # Roo Code is NOT installed locally, must remain DISCOVERED (never marked OPERATIONAL)
        self.assertEqual(reg.get("tool-roo-code").integration_status, "DISCOVERED")

        matrix = reg.get_workflow_matrix()
        self.assertEqual(len(matrix), 10)
        self.assertIn("tool-chrome-devtools-mcp", matrix["Browser Testing"])
        self.assertIn("tool-playwright-cli", matrix["Browser Testing"])
        self.assertIn("tool-coderabbit", matrix["Code Review"])

        # IntegrationRegistry contains all 5 Antigravity integrations + Core wiring
        core = EngineeringIntelligenceCore(ROOT)
        integ_reg = core.integrations
        for iid in ["coderabbit", "ralph-loop", "context7", "conductor", "mobbin"]:
            self.assertIsNotNone(integ_reg.get(iid))
        self.assertEqual(integ_reg.get("mobbin").status, IntegrationStatus.DEGRADED)


if __name__ == "__main__":
    unittest.main()
