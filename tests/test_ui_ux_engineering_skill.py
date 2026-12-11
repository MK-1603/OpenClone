"""Test suite for UI/UX Engineering Skill and Visual QA Engine."""
import unittest
from pathlib import Path

from src.openclone.blueprint.models import PageDefinition, PageCategory, LayoutType
from src.openclone.blueprint.wireframes import WireframeEngine
from src.openclone.skills.engine import SkillRegistry, SkillSelector
from src.openclone.skills.ui_ux_engineering import (
    UIUXEngineeringEngine,
    DesignArchetype,
    VisualQAScorecard,
)


class TestUIUXEngineeringSkill(unittest.TestCase):
    """Tests for UI/UX Engineering skill registration, tokens, anti-slop, and Visual QA."""

    def setUp(self):
        self.registry = SkillRegistry()
        self.engine = UIUXEngineeringEngine()

    def test_skill_registration_and_path_resolution(self):
        skill = self.registry.get("ui-ux-engineering")
        self.assertIsNotNone(skill)
        self.assertEqual(skill.category, "design")
        self.assertEqual(skill.precedence, 9)

        resolved = self.registry.resolve_path("ui-ux-engineering")
        self.assertIsNotNone(resolved)
        self.assertTrue(resolved.exists())

    def test_archetype_token_differentiation(self):
        fin_tokens = self.engine.generate_design_system_tokens(DesignArchetype.FINANCIAL_DASHBOARD)
        dev_tokens = self.engine.generate_design_system_tokens(DesignArchetype.AI_DEVELOPER_TOOL)
        saas_tokens = self.engine.generate_design_system_tokens(DesignArchetype.SAAS_ADMIN_APP)

        # Tokens must genuinely differ across archetypes
        self.assertNotEqual(fin_tokens["color_palette"]["brand_accent"], dev_tokens["color_palette"]["brand_accent"])
        self.assertIn("Roboto Mono", fin_tokens["font_family"])
        self.assertIn("JetBrains Mono", dev_tokens["font_family"])
        self.assertEqual(fin_tokens["density"], "compact")

    def test_anti_slop_audit(self):
        slop_markup = """
        <div class="min-h-screen bg-slate-950">
          <div class="from-purple-600 to-indigo-600 blur-3xl"></div>
          <div class="grid grid-cols-4 total users">
            <div class="backdrop-blur bg-white/5">Card 1</div>
          </div>
        </div>
        """
        is_clean, violations = self.engine.audit_anti_slop(slop_markup, DesignArchetype.AI_DEVELOPER_TOOL)
        self.assertFalse(is_clean)
        self.assertGreaterEqual(len(violations), 2)

    def test_visual_qa_scorecard_evaluation(self):
        component_code = """
        import React from "react";
        export const Dashboard = () => (
          <div className="p-6 bg-[#0B0E14] text-white font-mono">
            <h1 className="text-xl font-bold">Ledger</h1>
            <table className="w-full tabular-nums">
              <tbody><tr><td>ETH</td><td>$3,400.00</td></tr></tbody>
            </table>
          </div>
        );
        """
        scorecard = self.engine.evaluate_visual_qa(component_code, DesignArchetype.FINANCIAL_DASHBOARD)
        self.assertIsInstance(scorecard, VisualQAScorecard)
        self.assertEqual(len(scorecard.dimensions), 10)
        self.assertGreaterEqual(scorecard.total_score, 70.0)

    def test_spatial_floorplan_and_alignment_checks(self):
        floorplan = self.engine.generate_layout_floorplan(
            "AgriPulse Telemetry",
            DesignArchetype.COMMAND_CENTER,
        )
        self.assertEqual(floorplan["grid_system"], "12-column symmetric baseline grid")
        self.assertTrue(floorplan["edge_symmetry"]["full_width_root"])
        self.assertTrue(floorplan["edge_symmetry"]["zero_dead_side_gaps"])
        self.assertIn("390px", floorplan["breakpoints"])
        self.assertIn("768px", floorplan["breakpoints"])
        self.assertIn("1440px", floorplan["breakpoints"])
        self.assertIn("SPATIAL FLOORPLAN", floorplan["ascii_floorplan"])

        page = PageDefinition(
            page_id="page-landing",
            title="Home",
            slug="/",
            category=PageCategory.PUBLIC,
            purpose="Primary showcase",
            layout=LayoutType.LANDING,
        )
        wf = WireframeEngine.generate_wireframe_for_page(page)
        self.assertIn("spatial_floorplan", wf)
        self.assertIn("1440px_desktop", wf["spatial_floorplan"]["breakpoints"])

        asym_markup = '<section class="w-full pl-8 pr-2 grid grid-cols-3"><div>A</div></section>'
        is_clean, violations = self.engine.audit_anti_slop(asym_markup, DesignArchetype.SAAS_ADMIN_APP)
        self.assertFalse(is_clean)
        joined = " ".join(violations).lower()
        self.assertIn("asymmetric", joined)
        self.assertIn("gap-*", joined)

        align_ok, align_issues = self.engine.audit_spatial_alignment(
            '<div class="ml-6 mr-2 grid grid-cols-4">x</div>'
        )
        self.assertFalse(align_ok)
        self.assertEqual(len(align_issues), 2)

    def test_skill_parity_and_cross_stack_flow(self):
        root = self.registry.root
        for skill_id in [
            "ui-ux-engineering",
            "frontend-engineering",
            "backend-engineering",
            "database-engineering",
            "ai-engineering",
        ]:
            s_path = root / "skills" / skill_id / "SKILL.md"
            self.assertTrue(s_path.exists(), f"Missing skills copy: {s_path}")
            self.assertIsNotNone(self.registry.get(skill_id))
            self.assertIsNotNone(self.registry.resolve_path(skill_id))

        selector = SkillSelector(registry=self.registry)
        res = selector.select("Build a full-stack AI SaaS app with UI/UX dashboard, backend API, PostgreSQL database, and RAG embeddings")
        selected = [s.id for s in res["selected_skills"]]
        for sid in [
            "ui-ux-engineering",
            "frontend-engineering",
            "backend-engineering",
            "database-engineering",
            "ai-engineering",
        ]:
            self.assertIn(sid, selected)
        self.assertLess(selected.index("ui-ux-engineering"), selected.index("frontend-engineering"))
        self.assertLess(selected.index("frontend-engineering"), selected.index("backend-engineering"))
        self.assertLess(selected.index("backend-engineering"), selected.index("database-engineering"))
        self.assertLess(selected.index("database-engineering"), selected.index("ai-engineering"))


if __name__ == "__main__":
    unittest.main()
