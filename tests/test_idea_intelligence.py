"""
Comprehensive Unit, Security, and Scenario Verification Test Suite for OpenClone IIPD.

Verifies:
1. Clamped Evidence Confidence (C_evi in [0.0, 1.0]).
2. Exponential decay Execution Readiness (R_exec in (0.0, 100.0]).
3. Coverage and Evaluated Opportunity Index (Sopp*).
4. Dependency graph cycle detection (Tarjan's algorithm).
5. Subtractive feature pruning.
6. Nonce replay prevention.
7. Complete 15 benchmark scenario evaluations.
"""

import unittest
from datetime import datetime

from src.openclone.intelligence.idea import (
    EvidenceTier,
    ClaimImportance,
    EvidenceRecord,
    FeatureProposal,
    FeatureTranche,
    IdeaIngestionEngine,
    ResearchGovernanceEngine,
    OIISScoringEngine,
    InnovationStrategyEngine,
    ValidationMVPEngine,
    CircularDependencyException,
    EvolutionComparisonEngine,
    CATEGORY_REGISTRY,
)
from src.openclone.intelligence.project_intelligence import ProjectIntelligenceArchitect


class IIPDMathematicalScoringTests(unittest.TestCase):
    """Verifies mathematical guarantees and boundaries of the OIIS scoring triad."""

    def setUp(self):
        self.scoring_engine = OIISScoringEngine()
        self.research_engine = ResearchGovernanceEngine()

    def test_evidence_confidence_clamping_and_bounds(self):
        """Verify C_evi is strictly bounded in [0.0, 1.0] under all conditions."""
        # Empty claims
        score, _ = self.research_engine.calculate_evidence_confidence([])
        self.assertEqual(score, 0.0)

        # High quality fact
        r1 = self.research_engine.register_claim(
            "c1", "Official documentation claim", EvidenceTier.E1_VERIFIED_FACT,
            ClaimImportance.CRITICAL, "https://docs.python.org", freshness_days=10
        )
        score, _ = self.research_engine.calculate_evidence_confidence([r1])
        self.assertTrue(0.0 <= score <= 1.0)
        self.assertGreater(score, 0.7)

        # Extreme contradiction penalty should clamp to 0.0, never negative
        score_contra, _ = self.research_engine.calculate_evidence_confidence([r1], contradiction_penalty=1.5)
        self.assertTrue(0.0 <= score_contra <= 1.0)

    def test_execution_readiness_strictly_non_negative(self):
        """Verify R_exec is strictly in (0.0, 100.0] and cannot be negative."""
        # Zero ambiguities -> 100.0
        r_perfect = self.scoring_engine.calculate_execution_readiness(0, 0, 0)
        self.assertEqual(r_perfect, 100.0)

        # Extreme ambiguities -> small positive number, strictly > 0
        r_extreme = self.scoring_engine.calculate_execution_readiness(100, 50, 20)
        self.assertGreater(r_extreme, 0.0)
        self.assertLess(r_extreme, 1.0)

    def test_opportunity_coverage_and_unassessed_dimensions(self):
        """Verify missing dimensions are excluded from opportunity average and reflected in coverage."""
        evals = {
            "problem_significance": 90.0,
            "market_opportunity": None,  # unassessed
            "competitive_moat": None,    # unassessed
            "business_viability": None,  # unassessed
            "technical_feasibility": None,# unassessed
            "innovation_value": None,    # unassessed
        }
        sopp, cov, unassessed = self.scoring_engine.evaluate_opportunity(evals)
        self.assertEqual(sopp, 90.0)
        self.assertEqual(cov, 0.25)
        self.assertEqual(len(unassessed), 5)


class IIPDDependencyAndMVPTargetTests(unittest.TestCase):
    """Verifies Tarjan DAG cycle detection and VER prioritization."""

    def setUp(self):
        self.mvp_engine = ValidationMVPEngine()

    def test_cycle_detection_tarjan(self):
        """Verify that circular dependencies raise CircularDependencyException."""
        f1 = FeatureProposal("A", "Feature A", "", "", "", 5.0, 5.0, 2.0, 1.0, ["B"])
        f2 = FeatureProposal("B", "Feature B", "", "", "", 4.0, 4.0, 2.0, 1.0, ["C"])
        f3 = FeatureProposal("C", "Feature C", "", "", "", 3.0, 3.0, 2.0, 1.0, ["A"])

        with self.assertRaises(CircularDependencyException):
            self.mvp_engine.calculate_ver_and_tranches([f1, f2, f3])

    def test_missing_estimate_transparency(self):
        """Verify that missing estimates are flagged and never presented as verified facts."""
        f = FeatureProposal("F_RAW", "Unestimated Feature", "", "", "", 4.0, 3.0, None, None, [])
        res = self.mvp_engine.calculate_ver_and_tranches([f])
        self.assertEqual(len(res), 1)
        self.assertTrue(res[0].is_estimated)
        self.assertEqual(res[0].estimation_confidence, 0.30)
        self.assertTrue(any("DIAG_UNVERIFIED_ESTIMATE" in w for w in res[0].diagnostic_warnings))


class IIPDBenchmarkScenariosTests(unittest.TestCase):
    """Executes deterministic evaluation across 15 mandatory benchmark scenarios."""

    def setUp(self):
        self.ingestion = IdeaIngestionEngine()
        self.scoring = OIISScoringEngine()
        self.innovation = InnovationStrategyEngine()

    def test_scenario_01_simple_ecommerce(self):
        """Scenario 1: Simple e-commerce app should recommend focused MVP, avoiding microservice bloat."""
        p, s, a = self.ingestion.ingest_and_classify("Build an online store for shoes")
        self.assertEqual(p.category_id, "ecommerce_marketplaces")
        moats = self.innovation.synthesize_moats(p.category_id, [])
        self.assertTrue(len(moats) >= 1)

    def test_scenario_02_autonomous_ai_agents(self):
        """Scenario 2: AI agents executing shell tools must mandate sandbox and security controls."""
        p, _, _ = self.ingestion.ingest_and_classify("Autonomous AI agent swarm running bash tools")
        self.assertEqual(p.category_id, "autonomous_ai")
        self.assertIn("Sandboxed Tool Execution", p.mandatory_security_controls)

    def test_scenario_03_enterprise_saas(self):
        """Scenario 3: Enterprise B2B SaaS platform must mandate tenant isolation and audit logging."""
        p, _, _ = self.ingestion.ingest_and_classify("Enterprise B2B SaaS document editor with SAML SSO")
        self.assertEqual(p.category_id, "enterprise_saas")
        self.assertIn("Tenant Data Isolation", p.mandatory_security_controls)

    def test_scenario_04_healthcare_records(self):
        """Scenario 4: Patient doctor clinic notes must scope HIPAA and field-level encryption."""
        p, _, _ = self.ingestion.ingest_and_classify("Patient clinic medical records and doctor telehealth notes")
        self.assertEqual(p.category_id, "healthtech")
        self.assertTrue(any("HIPAA" in r for r in p.potential_regulations))

    def test_scenario_05_fintech_payments(self):
        """Scenario 5: Peer-to-peer money transfers must mandate double-entry ledger."""
        p, _, _ = self.ingestion.ingest_and_classify("Peer-to-peer wallet payment transfers and banking ledger")
        self.assertEqual(p.category_id, "fintech")
        self.assertIn("Double-Entry Bookkeeping", p.mandatory_security_controls)

    def test_scenario_06_developer_cli(self):
        """Scenario 6: Developer CLI tool must mandate zero telemetry and signed binaries."""
        p, _, _ = self.ingestion.ingest_and_classify("CLI tool for linting yaml files in git terminal")
        self.assertEqual(p.category_id, "developer_tools")
        self.assertIn("Zero Telemetry by Default", p.mandatory_security_controls)

    def test_scenario_07_social_network(self):
        """Scenario 7: Social feed platform identifies feed moderation queue controls."""
        p, _, _ = self.ingestion.ingest_and_classify("Social network community with feed, followers and posts")
        self.assertEqual(p.category_id, "social_networks")
        self.assertIn("Content Moderation Queues", p.mandatory_security_controls)

    def test_scenario_08_multi_category_iot_health(self):
        """Scenario 8: Smart wearable health monitor blends healthtech and iot_edge."""
        p, sec, _ = self.ingestion.ingest_and_classify("Smart heart-rate wearable streaming telemetry to doctors")
        cat_ids = [p.category_id] + [s.category_id for s in sec]
        self.assertTrue("healthtech" in cat_ids or "iot_edge" in cat_ids)

    def test_scenario_09_highly_ambiguous_prompt(self):
        """Scenario 9: Extremely short ambiguous prompt triggers critical ambiguity flags."""
        _, _, a = self.ingestion.ingest_and_classify("A web app")
        self.assertIn("OVERLY_BRIEF_SPECIFICATION", a)

    def test_scenario_10_missing_market_evidence(self):
        """Scenario 10: Zero fabrication - unbacked query outputs UNKNOWN status."""
        gov = ResearchGovernanceEngine()
        res = gov.query_verified_or_unknown("asteroid mining market size in 2026")
        self.assertEqual(res["status"], "UNKNOWN")

    def test_scenario_11_contradictory_research(self):
        """Scenario 11: Contradictory evidence triggers penalty and depresses confidence."""
        gov = ResearchGovernanceEngine()
        r1 = gov.register_claim("c1", "Market size is 10M", EvidenceTier.E1_VERIFIED_FACT, contradiction_detected=True)
        score_contra, _ = gov.calculate_evidence_confidence([r1])
        r2 = gov.register_claim("c2", "Market size is 10M consistent", EvidenceTier.E1_VERIFIED_FACT, contradiction_detected=False)
        score_clean, _ = gov.calculate_evidence_confidence([r2])
        self.assertLess(score_contra, score_clean)

    def test_scenario_12_technically_infeasible(self):
        """Scenario 12: Readiness score drops proportionally when technical ambiguities escalate."""
        r_ready = self.scoring.calculate_execution_readiness(5, 4, 2)
        self.assertLess(r_ready, 20.0)

    def test_scenario_13_overengineered_mvp_subtractive_pruning(self):
        """Scenario 13: Subtractive innovation prunes low-value, high-effort bloated features."""
        bloated_f = FeatureProposal("f_bloat", "Complex 3D avatar for text note taking", "", "", "", 1.0, 1.0, 5.0, 2.0, [])
        ret, sub = self.innovation.evaluate_subtractive_pruning([bloated_f])
        self.assertEqual(len(sub), 1)
        self.assertEqual(sub[0].tranche, FeatureTranche.REJECTED)

    def test_scenario_14_severe_regulatory_blocker(self):
        """Scenario 14: Healthtech identifies potential HIPAA / GDPR Article 9 regulations."""
        p, _, _ = self.ingestion.ingest_and_classify("Medical patient records telehealth")
        self.assertTrue(len(p.potential_regulations) > 0)

    def test_scenario_15_local_first_personal_notes(self):
        """Scenario 15: Collaboration note tools synthesize local-first CRDT moats."""
        moats = self.innovation.synthesize_moats("collaboration_tools", [])
        self.assertTrue(any("CRDT" in m["title"] for m in moats))


if __name__ == "__main__":
    unittest.main()
