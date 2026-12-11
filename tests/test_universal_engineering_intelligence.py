"""Comprehensive tests for OpenClone Universal Engineering Intelligence Core,

External Repositories, 20 ML Algorithms, and 20 Engineering Departments.
"""
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from src.openclone.intelligence.core import EngineeringIntelligenceCore, get_intelligence_core
from src.openclone.intelligence.skill_registry import SkillRegistry, SkillCategory, SkillMaturity
from src.openclone.intelligence.tool_registry import ToolRegistry, ToolCategory, ToolStatus
from src.openclone.intelligence.agent_registry import AgentRegistry, AgentTier, AgentStatus
from src.openclone.intelligence.integration_registry import IntegrationRegistry, IntegrationCategory, IntegrationStatus
from src.openclone.intelligence.capability_discovery import CapabilityDiscoveryEngine
from src.openclone.intelligence.ml import (
    get_all_algorithms,
    ModelSelectionEngine,
    ModelRecommendationRequest,
    MLTaskType,
    MLCategory,
    InterpretabilityLevel,
    PurePythonLinearRegression,
    PurePythonLogisticRegression,
    PurePythonKNN,
    PurePythonKMeans,
)
from src.openclone.workforce.departments import DepartmentRegistry, DepartmentTier
from src.openclone.skills.ponytail_adapter import PonytailDisciplineEngine
from src.openclone.uiux.hallmark_adapter import HallmarkFrontendEngine, HallmarkComponentSpec
from src.openclone.uiux.impeccable_auditor import ImpeccableAuditor
from src.openclone.reverse_engineering.rea_adapter import REAReverseEngineeringEngine, REAInspectionScope
from src.openclone.intelligence.graphify_indexer import GraphifyCodebaseEngine
from src.openclone.intelligence.research.scrapling_adapter import ScraplingWebEngine
from src.openclone.intelligence.research.last30days_adapter import Last30DaysEngine
from src.openclone.intelligence.docs.humanizer_engine import HumanizerDocumentationEngine
from src.openclone.intelligence.diagrams.diagram_engine import DiagramDesignEngine, DiagramSpecification, DiagramType, DiagramEntity, DiagramConnection


class UniversalEngineeringIntelligenceTests(unittest.TestCase):
    """Test suite verifying all modules of the upgraded Engineering Intelligence Core."""

    def setUp(self):
        self.core = EngineeringIntelligenceCore(ROOT)

    # 1. SkillRegistry Tests
    def test_skill_registry_discovery_and_intent(self):
        skills = self.core.skills.list_all()
        self.assertGreaterEqual(len(skills), 12)
        
        # Test intent discovery
        matched = self.core.skills.discover_by_intent("I need to build an accessible UI with clean typography and spacing")
        matched_ids = [s.id for s in matched]
        self.assertTrue(any("uiux" in sid or "taste" in sid or "hallmark" in sid or "impeccable" in sid for sid in matched_ids))

        # Test activation/deactivation
        self.assertTrue(self.core.skills.activate("skill-architecture-design"))
        self.assertTrue(self.core.skills.is_active("skill-architecture-design"))
        self.assertTrue(self.core.skills.deactivate("skill-architecture-design"))
        self.assertFalse(self.core.skills.is_active("skill-architecture-design"))

        # Test duplicate detection
        dupes = self.core.skills.detect_duplicates()
        self.assertEqual(len(dupes), 0, "No duplicate skills should exist in canonical registry.")

    # 2. ToolRegistry Tests
    def test_tool_registry_health_and_dependencies(self):
        tools = self.core.tools.list_all()
        self.assertGreaterEqual(len(tools), 7)
        
        # Git and Python should be available
        git_tool = self.core.tools.get("tool-git")
        self.assertIsNotNone(git_tool)
        self.assertEqual(git_tool.check_health(), ToolStatus.AVAILABLE)

        py_tool = self.core.tools.get("tool-python")
        self.assertIsNotNone(py_tool)
        self.assertEqual(py_tool.check_health(), ToolStatus.AVAILABLE)

        deps = self.core.tools.verify_dependencies(["tool-git", "tool-python", "non_existent_tool"])
        self.assertEqual(deps["tool-git"], ToolStatus.AVAILABLE)
        self.assertEqual(deps["non_existent_tool"], ToolStatus.UNINSTALLED)

    # 3. AgentRegistry Tests
    def test_agent_registry_lifecycle_and_delegation(self):
        agents = self.core.agents.list_all()
        self.assertGreaterEqual(len(agents), 10)
        
        pia = self.core.agents.get("agent-project-intelligence-architect")
        self.assertIsNotNone(pia)
        self.assertEqual(pia.tier, AgentTier.ORCHESTRATOR)

        # Test task delegation
        self.assertTrue(self.core.agents.assign_task(pia.id, "Synthesize Sets A-D for new enterprise application"))
        self.assertEqual(pia.status, AgentStatus.ASSIGNED)
        self.assertTrue(self.core.agents.complete_task(pia.id))
        self.assertEqual(pia.status, AgentStatus.COMPLETED)

    # 4. IntegrationRegistry & 10 External Repositories Tests
    def test_integration_registry_all_10_repositories(self):
        integrations = self.core.integrations.list_all()
        self.assertGreaterEqual(len(integrations), 10)
        integ_map = {i.integration_id: i for i in integrations}

        required_10 = [
            "ponytail",
            "hallmark",
            "last30days",
            "humanizer",
            "impeccable",
            "rea",
            "graphify",
            "taste-skill",
            "scrapling",
            "diagram-design",
        ]
        for req_id in required_10:
            self.assertIn(req_id, integ_map, f"Missing required external integration: {req_id}")
            item = integ_map[req_id]
            self.assertTrue(item.github_repo.startswith("https://github.com/"))
            self.assertTrue(item.license_info != "")
            self.assertIn(item.status, [IntegrationStatus.READY, IntegrationStatus.CONFIGURED, IntegrationStatus.VALIDATED])

    # 5. Capability Discovery Engine (Selective Activation)
    def test_capability_discovery_selective_activation(self):
        plan = self.core.plan_capabilities("Build a high-performance REST API with database transactions")
        self.assertIn("backend", plan.identified_sectors)
        self.assertNotIn("computer_vision", plan.identified_sectors)
        self.assertGreater(len(plan.selected_skills), 0)
        self.assertLessEqual(len(plan.selected_skills), 5, "Discovery must selectively constrain active skills.")

    # 6. Machine Learning Intelligence: Exhaustive 20 Algorithms Inventory
    def test_ml_intelligence_20_algorithms(self):
        algos = get_all_algorithms()
        self.assertEqual(len(algos), 20, "Exactly 20 ML algorithms must be present in canonical inventory.")

        # Check Category distribution: 5 Regression/Classification, 4 Ensemble, 5 Clustering/Dim, 6 Deep Learning
        cats = [a.category for a in algos.values()]
        self.assertEqual(cats.count(MLCategory.REGRESSION_AND_CLASSIFICATION), 5)
        self.assertEqual(cats.count(MLCategory.ENSEMBLE_LEARNING), 4)
        self.assertEqual(cats.count(MLCategory.CLUSTERING_AND_DIMENSIONALITY), 5)
        self.assertEqual(cats.count(MLCategory.DEEP_LEARNING), 6)

        # Check all algorithms have complete mathematical and complexity specifications
        for aid, a in algos.items():
            self.assertTrue(len(a.mathematical_foundation) > 20, f"Algorithm {aid} missing mathematical foundation")
            self.assertTrue(len(a.working_principle) > 20, f"Algorithm {aid} missing working principle")
            self.assertTrue(a.complexity.training_time != "", f"Algorithm {aid} missing training complexity")
            self.assertTrue(a.complexity.inference_time != "", f"Algorithm {aid} missing inference complexity")
            self.assertTrue(len(a.preprocessing_requirements) > 0, f"Algorithm {aid} missing preprocessing requirements")

    # 7. Model Selection Engine Tests
    def test_model_selection_engine(self):
        selector = ModelSelectionEngine()
        
        # Test Tabular Classification -> should recommend XGBoost or Random Forest
        req_tabular = ModelRecommendationRequest(
            task_type=MLTaskType.BINARY_CLASSIFICATION,
            dataset_sample_count=50000,
            feature_dimension_count=30,
            data_distribution="tabular_dense",
        )
        recs = selector.recommend_model(req_tabular)
        self.assertGreater(len(recs), 0)
        top = recs[0].algorithm_id
        self.assertIn(top, ["xgboost", "random_forest", "gradient_boosting", "logistic_regression"])

        # Test High Interpretability requirement -> should favor Linear/Logistic/Decision Trees
        req_interp = ModelRecommendationRequest(
            task_type=MLTaskType.REGRESSION,
            dataset_sample_count=2000,
            feature_dimension_count=10,
            interpretability_priority=InterpretabilityLevel.HIGH,
        )
        recs_interp = selector.recommend_model(req_interp)
        self.assertEqual(recs_interp[0].algorithm_id, "linear_regression")

    # 8. Pure Python Machine Learning Implementations
    def test_pure_python_ml_implementations(self):
        # 1. Linear Regression
        lr = PurePythonLinearRegression()
        X = [[1.0], [2.0], [3.0], [4.0]]
        y = [2.0, 4.0, 6.0, 8.0]
        lr.fit(X, y, lr=0.01, epochs=300)
        preds = lr.predict([[5.0]])
        self.assertAlmostEqual(preds[0], 10.0, delta=0.5)

        # 2. Logistic Regression
        log_reg = PurePythonLogisticRegression()
        X_b = [[0.1, 0.2], [0.2, 0.1], [0.8, 0.9], [0.9, 0.8]]
        y_b = [0, 0, 1, 1]
        log_reg.fit(X_b, y_b, lr=0.1, epochs=200)
        p_class = log_reg.predict([[0.85, 0.85]])
        self.assertEqual(p_class[0], 1)

        # 3. KNN
        knn = PurePythonKNN(k=1)
        knn.fit([[0.0], [1.0], [10.0]], [0, 0, 1])
        self.assertEqual(knn.predict([[0.2]])[0], 0)
        self.assertEqual(knn.predict([[9.8]])[0], 1)

        # 4. KMeans
        kmeans = PurePythonKMeans(k=2, max_iter=20)
        pts = [[0.0, 0.0], [0.1, 0.1], [10.0, 10.0], [10.1, 10.1]]
        labels = kmeans.fit(pts)
        self.assertEqual(labels[0], labels[1])
        self.assertEqual(labels[2], labels[3])
        self.assertNotEqual(labels[0], labels[2])

    # 9. 20 Engineering Departments Registry Tests
    def test_all_20_engineering_departments(self):
        dept_reg = DepartmentRegistry()
        depts = dept_reg.list_all()
        self.assertEqual(len(depts), 20, "All 20 engineering departments must be formally registered.")
        
        dept_ids = [d.department_id for d in depts]
        expected_ids = [
            "software-architecture", "foundation-engineering", "frontend-engineering",
            "backend-engineering", "database-engineering", "infrastructure-engineering",
            "devops-engineering", "security-engineering", "ai-engineering", "ml-engineering",
            "data-engineering", "mlops", "uiux-engineering", "product-management",
            "quality-assurance", "technical-documentation", "reverse-engineering",
            "research-intelligence", "codebase-intelligence", "technical-visualization",
        ]
        for eid in expected_ids:
            self.assertIn(eid, dept_ids, f"Missing department: {eid}")
            dept = dept_reg.get(eid)
            self.assertTrue(len(dept.responsibilities) > 0)
            self.assertTrue(len(dept.quality_standards) > 0)
            self.assertTrue("input_contract" in dept.to_dict())

    # 10. Ponytail Code Discipline Engine Tests
    def test_ponytail_discipline_engine(self):
        pe = PonytailDisciplineEngine()
        orig = "def add(a, b):\n    return a + b\n"
        mod = "class AddServiceFactoryManager:\n    def get(self):\n        pass\n"
        audit = pe.audit_change(orig, mod)
        self.assertFalse(audit.approved, "Speculative abstractions should be flagged.")
        self.assertGreater(len(audit.unnecessary_abstractions_detected), 0)

    # 11. Hallmark Frontend Engine Tests
    def test_hallmark_frontend_engine(self):
        h = HallmarkFrontendEngine()
        bad_markup = '<div class="bg-gradient-to-r from-purple-500 to-indigo-600 rounded-3xl">Unlock the power of Next-Gen AI</div>'
        res = h.validate_markup(bad_markup)
        self.assertFalse(res["passed"])
        self.assertGreater(len(res["violations"]), 0)

        good_markup = '<main class="border border-zinc-800 bg-zinc-950 p-6"><h1 class="text-sm font-mono uppercase">Dashboard</h1></main>'
        res_good = h.validate_markup(good_markup)
        self.assertTrue(res_good["passed"])

    # 12. Impeccable UI/UX Auditor Tests
    def test_impeccable_auditor(self):
        auditor = ImpeccableAuditor()
        content = '<div class="p-[16px] m-[8px] text-sm leading-normal">Valid</div>'
        rep = auditor.audit_css_or_markup(content)
        self.assertEqual(rep.grid_compliance_pct, 100.0)
        self.assertEqual(auditor.calibrate_spacing(15), 16)

    # 13. REA Reverse Engineering Adapter Tests
    def test_rea_adapter_authorization_guard(self):
        rea = REAReverseEngineeringEngine(ROOT)
        unauth_scope = REAInspectionScope(
            target_binary_path="sample.bin",
            target_sha256="",
            authorized_actor="",
            authorization_digest="",
        )
        with self.assertRaises(PermissionError):
            rea.inspect_artifact(unauth_scope)

        auth_scope = REAInspectionScope(
            target_binary_path="sample.bin",
            target_sha256="abc1234567890abcdef1234567890abcdef",
            authorized_actor="SecurityLead",
            authorization_digest="DIGEST-99887766554433221100",
        )
        res = rea.inspect_artifact(auth_scope)
        self.assertTrue(res.integrity_verified)
        self.assertGreater(len(res.discovered_symbols), 0)

    # 14. Graphify Codebase Engine Tests
    def test_graphify_codebase_indexer(self):
        engine = GraphifyCodebaseEngine(ROOT / "src" / "openclone" / "intelligence")
        summary = engine.scan_and_index(max_files=10)
        self.assertEqual(summary["status"], "INDEXED")
        self.assertGreater(summary["total_nodes"], 0)

    # 15. Scrapling Web Intelligence Tests
    def test_scrapling_domain_allowlist(self):
        scrapling = ScraplingWebEngine()
        self.assertTrue(scrapling.is_domain_permitted("https://docs.python.org/3/library/ast.html"))
        self.assertFalse(scrapling.is_domain_permitted("https://untrusted-darknet-site.com/exploit"))

        html = "<html><head><title>Docs</title></head><body><h1>Guide</h1><p>Text</p><pre><code>print('hi')</code></pre></body></html>"
        doc = scrapling.extract_structured_content(html, "https://docs.python.org/3/library/ast.html")
        self.assertEqual(doc.title, "Docs")
        self.assertIn("Guide", doc.headings)
        self.assertEqual(len(doc.code_blocks), 1)

    # 16. Last30Days Research Engine Tests
    def test_last30days_research_engine(self):
        engine = Last30DaysEngine()
        report = engine.summarize_recent_trends("Next.js App Router server components")
        self.assertTrue(report.zero_fabrication_verified)
        self.assertEqual(report.window_days, 30)
        self.assertGreater(report.findings_count, 0)

    # 17. Humanizer Documentation Engine Tests
    def test_humanizer_documentation_engine(self):
        h = HumanizerDocumentationEngine()
        text = "In today's fast-paced digital world, leveraging AI allows us to delve into solutions."
        card = h.audit_prose(text)
        self.assertGreater(len(card.flagged_robotic_phrases), 0)
        polished = h.humanize_text(text)
        self.assertNotIn("delve into", polished)
        self.assertNotIn("leveraging", polished)

    # 18. Diagram Design Visual Engine Tests
    def test_diagram_design_engine(self):
        engine = DiagramDesignEngine()
        spec = DiagramSpecification(
            title="E-Commerce Architecture",
            diagram_type=DiagramType.ARCHITECTURE,
            entities=[
                DiagramEntity(id="client", label="Web Browser", technology="Next.js"),
                DiagramEntity(id="api", label="API Gateway", technology="FastAPI"),
            ],
            connections=[
                DiagramConnection(source_id="client", target_id="api", label="HTTPS / JSON"),
            ],
        )
        mermaid = engine.render_mermaid(spec)
        self.assertIn("```mermaid", mermaid)
        self.assertIn("flowchart TD", mermaid)
        self.assertIn("client", mermaid)
        self.assertIn("api", mermaid)


if __name__ == "__main__":
    unittest.main()
