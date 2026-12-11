"""Phase 22 Real-World Acceptance Tests (TEST 1 through TEST 15)."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import time
import urllib.request

from src.openclone.dashboard.evolution_server import EvolutionDashboardServer
from src.openclone.evolution.discovery import CallableSourceAdapter, RawDiscovery
from src.openclone.evolution.engine import EvolutionEngine
from src.openclone.harness.policy import PermissionType
from src.openclone.intelligence.tool_registry import ToolCategory, ToolDescriptor, ToolRegistry, ToolStatus
from src.openclone.mie.registry import ModelRegistry
from src.openclone.orchestration.master_agent import ExecutionPattern, MasterAgentEngine
from src.openclone.self_upgrade.executor import UpgradePatch
from src.openclone.workforce.a2a import A2ABus
from src.openclone.workforce.specialist_catalog import SpecialistCatalog


def _make_official_adapter(items):
    return CallableSourceAdapter(
        name="official-github-test",
        url="https://api.github.com/repos/modelcontextprotocol/specification/releases/latest",
        category="agent_ecosystem",
        fn=lambda: items,
    )


def test_01_daily_technology_discovery(tmp_path: Path):
    """TEST 1 — DAILY TECHNOLOGY DISCOVERY: query sources and persist discoveries."""
    disc = RawDiscovery(
        name="MCP-2026-Spec",
        category="agent_ecosystem",
        source_url="https://api.github.com/repos/modelcontextprotocol/specification/releases/latest",
        source_title="MCP Spec v2.1",
        source_type="github_release",
        version="v2.1.0",
        release_date="2026-12-01T00:00:00Z",
        summary="Official MCP specification update with enhanced tool schemas.",
        verified_signature=True,
    )
    eng = EvolutionEngine(tmp_path, adapters=[_make_official_adapter([disc])])
    res = eng.run_discovery_scan("daily")
    assert res["stored_count"] == 1
    persisted = eng.list_discoveries()
    assert len(persisted) == 1
    assert persisted[0]["name"] == "MCP-2026-Spec"
    assert persisted[0]["status"] == "VERIFIED"


def test_02_source_verification_rejects_unverified_auto_trust(tmp_path: Path):
    """TEST 2 — SOURCE VERIFICATION: unverified discovery is not trusted automatically."""
    unverified = RawDiscovery(
        name="RandomBlogTool",
        category="ai_tools",
        source_url="https://untrusted-blog.example.com/post",
        source_title="Hype AI Tool",
        source_type="unknown_blog",
        version="0.0.1-alpha",
        release_date=None,
        summary="Experimental unverified tool.",
        verified_signature=False,
    )
    eng = EvolutionEngine(tmp_path, adapters=[_make_official_adapter([unverified])])
    res = eng.run_discovery_scan("daily")
    assert res["unverified_count"] == 1
    persisted = eng.list_discoveries()
    assert persisted[0]["status"] == "UNVERIFIED"
    assert len(eng.knowledge.search("RandomBlogTool")) == 0


def test_03_duplicate_detection(tmp_path: Path):
    """TEST 3 — DUPLICATE DETECTION: discovering same technology twice deduplicates."""
    disc = RawDiscovery(
        name="A2A-Spec",
        category="agent_ecosystem",
        source_url="https://api.github.com/repos/google/A2A/releases/latest",
        source_title="A2A v1.0",
        source_type="github_release",
        version="v1.0.0",
        release_date="2026-12-01T00:00:00Z",
        summary="Official Agent2Agent release.",
        verified_signature=True,
    )
    eng = EvolutionEngine(tmp_path, adapters=[_make_official_adapter([disc])])
    first = eng.run_discovery_scan("daily")
    second = eng.run_discovery_scan("daily")
    assert first["stored_count"] == 1
    assert second["stored_count"] == 0
    assert second["deduplicated_count"] == 1
    assert len(eng.list_discoveries()) == 1


def test_04_capability_gap_detection(tmp_path: Path):
    """TEST 4 — CAPABILITY GAP DETECTION: identify capability absent from registry."""
    disc = RawDiscovery(
        name="QuantumVectorIndex",
        category="developer_ecosystem",
        source_url="https://github.com/example/qvi/releases/latest",
        source_title="QuantumVectorIndex v1.2",
        source_type="github_release",
        version="v1.2.0",
        release_date="2026-12-01T00:00:00Z",
        summary="High-speed vector index not yet in OpenClone.",
        verified_signature=True,
    )
    eng = EvolutionEngine(tmp_path, adapters=[_make_official_adapter([disc])])
    eng.run_discovery_scan("daily")
    gaps = eng.gap_detector.list_gaps()
    assert any("QuantumVectorIndex" in g["problem_description"] for g in gaps)


def test_05_knowledge_update_provenance_and_rollback(tmp_path: Path):
    """TEST 5 — KNOWLEDGE UPDATE: version history, provenance, and rollback."""
    eng = EvolutionEngine(tmp_path, adapters=[])
    r1 = eng.knowledge.upsert_knowledge(
        topic="ai_models:gemini",
        category="ai_models",
        source_url="https://ai.google.dev/models",
        source_title="Gemini Docs v1",
        source_type="official_api",
        content_summary="Initial summary v1",
        confidence=0.9,
    )
    r2 = eng.knowledge.upsert_knowledge(
        topic="ai_models:gemini",
        category="ai_models",
        source_url="https://ai.google.dev/models",
        source_title="Gemini Docs v2",
        source_type="official_api",
        content_summary="Updated summary v2",
        confidence=0.95,
    )
    assert r1["version"] == 1 and r2["version"] == 2
    hist = eng.knowledge.get_history(r1["record_id"])
    assert len(hist) == 2
    rb = eng.knowledge.rollback_knowledge(r1["record_id"], 1)
    assert rb["version"] == 1
    hits = eng.knowledge.search("Initial summary v1")
    assert len(hits) == 1


def test_06_model_registry():
    """TEST 6 — MODEL REGISTRY: verify model availability and capability metadata."""
    reg = ModelRegistry()
    models = reg.list_models() if hasattr(reg, "list_models") else list(reg._models.values())
    assert len(models) > 0
    first = models[0]
    assert hasattr(first, "model_id") and hasattr(first, "capabilities")


def test_07_tool_registry_staging_and_permissions():
    """TEST 7 — TOOL REGISTRY: register staging tool with schema & permission metadata."""
    reg = ToolRegistry()
    tool = ToolDescriptor(
        id="tool-staging-probe",
        name="Staging Probe",
        version="1.0.0",
        category=list(ToolCategory)[0],
        description="Staging test tool",
        enabled=False,
        integration_status="STAGING",
        metadata={"input_schema": {"type": "object", "required": ["target"]}, "output_schema": {"type": "object", "required": ["status"]}},
    )
    reg.register_tool(tool) if hasattr(reg, "register_tool") else reg.register(tool)
    fetched = reg.get_tool("tool-staging-probe") if hasattr(reg, "get_tool") else reg.get("tool-staging-probe")
    assert fetched is not None
    assert fetched.integration_status == "STAGING"
    assert fetched.check_health() == ToolStatus.DISABLED


def test_08_scheduler_runs_in_background(tmp_path: Path):
    """TEST 8 — SCHEDULER: background scan executes independently of browser."""
    eng = EvolutionEngine(tmp_path, adapters=[_make_official_adapter([])])
    eng.scheduler.start(poll_interval_seconds=0.05)
    try:
        deadline = time.time() + 3.0
        while eng.scheduler.runs_completed < 1 and time.time() < deadline:
            time.sleep(0.05)
        assert eng.scheduler.runs_completed >= 1
    finally:
        eng.scheduler.stop()


def test_09_failure_recovery_on_unavailable_source(tmp_path: Path):
    """TEST 9 — FAILURE RECOVERY: source failure retries and records error cleanly."""
    attempts = {"count": 0}

    def broken():
        attempts["count"] += 1
        raise ConnectionError("Simulated network outage")

    bad_adapter = CallableSourceAdapter(
        name="broken-source",
        url="https://unreachable.invalid/feed.json",
        category="security",
        fn=broken,
        max_retries=2,
    )
    eng = EvolutionEngine(tmp_path, adapters=[bad_adapter])
    res = eng.run_discovery_scan("daily")
    assert attempts["count"] == 3  # 1 initial + 2 retries
    assert res["status"] == "ALL_SOURCES_UNAVAILABLE"
    assert len(res["errors"]) == 1
    health = eng.get_source_health()
    assert health[0]["available"] is False


def test_10_update_preservation_and_11_approval_control(tmp_path: Path):
    """TEST 10 & TEST 11 — UPDATE PRESERVATION & APPROVAL CONTROL (Level 4 blocked without approval)."""
    target = tmp_path / "module_x.py"
    target.write_text("VALUE = 1\n", encoding="utf-8")

    eng = EvolutionEngine(tmp_path, adapters=[])
    prop = eng.submit_update_proposal(
        update_level=4,
        title="Update module_x",
        description="Controlled Level 4 code update",
        target_module="module_x.py",
    )
    assert prop["status"] == "PENDING"

    patch = UpgradePatch(target_path="module_x.py", new_content="VALUE = 2\n")
    blocked = eng.apply_upgrade_proposal(prop["proposal_id"], patches=[patch])
    assert blocked["status"] == "BLOCKED_APPROVAL_REQUIRED"
    assert target.read_text(encoding="utf-8") == "VALUE = 1\n"

    eng.approve_proposal(prop["proposal_id"], approver="lead-architect")
    applied = eng.apply_upgrade_proposal(
        prop["proposal_id"],
        patches=[patch],
        validation_commands=[[sys.executable, "-c", "import pathlib; assert 'VALUE = 2' in pathlib.Path('module_x.py').read_text()"]],
    )
    assert applied["status"] == "SUCCEEDED"
    assert target.read_text(encoding="utf-8") == "VALUE = 2\n"


def test_12_rollback_on_failed_validation(tmp_path: Path):
    """TEST 12 — ROLLBACK: failed staging validation restores previous working version."""
    target = tmp_path / "service_y.py"
    target.write_text("OK = True\n", encoding="utf-8")

    eng = EvolutionEngine(tmp_path, adapters=[])
    prop = eng.submit_update_proposal(4, "Bad patch", "Should roll back", "service_y.py")
    eng.approve_proposal(prop["proposal_id"], approver="qa-lead")

    bad_patch = UpgradePatch(target_path="service_y.py", new_content="OK = False\n")
    res = eng.apply_upgrade_proposal(
        prop["proposal_id"],
        patches=[bad_patch],
        validation_commands=[[sys.executable, "-c", "import sys; sys.exit(1)"]],
    )
    assert res["status"] == "ROLLED_BACK"
    assert target.read_text(encoding="utf-8") == "OK = True\n"


def test_13_realtime_dashboard_api_and_sse(tmp_path: Path):
    """TEST 13 — REAL-TIME DASHBOARD: HTTP UI, REST endpoints, and SSE stream."""
    eng = EvolutionEngine(tmp_path, adapters=[_make_official_adapter([])])
    srv = EvolutionDashboardServer(eng, host="127.0.0.1", port=0)
    host, port = srv.start()
    try:
        base = f"http://{host}:{port}"
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        html = opener.open(f"{base}/", timeout=5).read().decode("utf-8")
        assert "OpenClone Evolution Center" in html
        ov = json.loads(opener.open(f"{base}/api/evolution/overview", timeout=5).read().decode("utf-8"))
        assert "system_health" in ov
        req = urllib.request.Request(f"{base}/api/evolution/scan", method="POST", data=b"{}")
        scan_res = json.loads(opener.open(req, timeout=5).read().decode("utf-8"))
        assert "scan_id" in scan_res
    finally:
        srv.stop()


def test_14_security_untrusted_content_cannot_execute_privileged_ops(tmp_path: Path):
    """TEST 14 — SECURITY: untrusted research content & invalid A2A signatures are blocked."""
    bus = A2ABus()
    try:
        bus.send_message(
            sender_id="external-untrusted",
            recipient_id="master-agent",
            task_id="t-sec",
            payload={"cmd": "rm -rf /"},
            signature="forged-signature",
        )
        assert False, "Expected PermissionError"
    except PermissionError:
        pass

    eng = EvolutionEngine(tmp_path, adapters=[])
    prop = eng.submit_update_proposal(4, "External payload", "Injected", "src/openclone/cli.py")
    blocked = eng.apply_upgrade_proposal(prop["proposal_id"], patches=[])
    assert blocked["status"] == "BLOCKED_APPROVAL_REQUIRED"


def test_15_master_agent_multistage_integration(tmp_path: Path):
    """TEST 15 — MASTER AGENT INTEGRATION: planning, A2A, execution, monitoring & feedback."""
    master = MasterAgentEngine(tmp_path)
    catalog = SpecialistCatalog()
    assert len(catalog.list_templates()) == 84  # 10 departments (A-J) + 29 UI/UX auditor agents

    res = master.execute_task(
        "Implement backend API endpoint and run automated verification tests",
        force_pattern=ExecutionPattern.SEQUENTIAL,
    )
    assert res["status"] == "SUCCEEDED"
    assert res["steps_completed"] >= 2
    assert res["a2a_messages"] >= 2
    metrics = master.evolution.feedback.get_metrics()
    assert metrics["total_executions"] >= 2


def test_16_feedback_weakness_detection_and_dedup(tmp_path: Path):
    """TEST 16 — FEEDBACK LOOP: repeated failures auto-generate & deduplicate Level-3 proposals."""
    eng = EvolutionEngine(tmp_path, adapters=[])
    eng.feedback.record_execution("backend-developer-agent", "t1", success=False, latency_ms=12.0, error_type="TimeoutError")
    eng.feedback.record_execution("backend-developer-agent", "t2", success=False, latency_ms=15.0, error_type="TimeoutError")

    scan1 = eng.run_discovery_scan("daily")
    assert scan1["feedback_proposals"] == 1
    pending = [p for p in eng.list_proposals() if p["target_module"] == "agent:backend-developer-agent"]
    assert len(pending) == 1
    assert pending[0]["update_level"] == 3
    assert pending[0]["status"] == "PENDING"

    scan2 = eng.run_discovery_scan("daily")
    assert scan2["feedback_proposals"] == 0
    pending_after = [p for p in eng.list_proposals() if p["target_module"] == "agent:backend-developer-agent"]
    assert len(pending_after) == 1


def test_17_daily_version_based_auto_upgrade(tmp_path: Path):
    """TEST 17 — DAILY AUTO-UPGRADE: newer verified version auto-updates L1/L2 & stages L3."""
    newer = RawDiscovery(
        name="taste-skill",
        category="ui_ux",
        source_url="https://github.com/MK-1603/OpenClone/releases/latest",
        source_title="taste-skill v3.1.0",
        source_type="github_release",
        version="3.1.0",
        release_date="2026-12-07T00:00:00Z",
        summary="Newer taste-skill release with enhanced layout checks.",
        verified_signature=True,
    )
    eng = EvolutionEngine(tmp_path, adapters=[_make_official_adapter([newer])])
    res = eng.check_and_auto_upgrade_daily(installed_versions={"taste-skill": "3.0.0"})
    assert res["status"] == "DAILY_CHECK_COMPLETED"
    assert len(res["auto_upgraded"]) == 1
    assert res["auto_upgraded"][0]["to"] == "3.1.0"
    assert len(res["staged_for_approval"]) == 1
    assert res["daily_report_id"].startswith("rep-")
    assert len(eng.knowledge.search("3.1.0")) >= 1


def test_18_uiux_skill_integration_demo_and_checklist():
    """TEST 18 — UI/UX INTEGRATION: all 9 skills, taste-skill v3.0.0, demo pages & checklists."""
    from src.openclone.uiux.checklist import ProjectChecklistGenerator

    repo_root = Path(__file__).resolve().parents[1]
    integ = ProjectChecklistGenerator.integrate_skills(repo_root)
    assert integ["total_skills"] == 9
    assert integ["skills_present_on_disk"] == 9
    taste = next(s for s in integ["skills"] if s["id"] == "taste-skill")
    assert taste["version"] == "3.0.0"

    demo_dir = repo_root / "examples" / "openclone-uiux-demo"
    for fname in ("styles.css", "landing.html", "public-site.html", "dashboard.html", "CHECKLIST.md"):
        assert (demo_dir / fname).exists(), f"Missing demo artifact {fname}"

    for ptype in ("landing_page", "public_site", "dashboard"):
        items = ProjectChecklistGenerator.generate_checklist("Demo", ptype)
        assert len(items) >= 11
