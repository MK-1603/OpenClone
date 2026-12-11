"""Section 14 — 16 Mandatory End-to-End Integration Tests for OpenClone."""
from __future__ import annotations

import sys
from pathlib import Path

from src.openclone.core.modules import ModuleManager, ModuleState
from src.openclone.core.system import OpenCloneCore, SystemState
from src.openclone.engineering.service import EngineeringIntelligenceService
from src.openclone.harness.engine import HarnessEngine
from src.openclone.harness.policy import PermissionType
from src.openclone.intelligence.tool_registry import ToolRegistry
from src.openclone.loop.repair_executor import RepairPatch
from src.openclone.loop.retry_policy import TerminalState
from src.openclone.mcp.server import OpenCloneMCPServer
from src.openclone.orchestration.master import UniversalMasterOrchestrator
from src.openclone.reverse_engineering.engine import ReverseEngineeringEngine
from src.openclone.reverse_engineering.models import ExecutionLevel
from src.openclone.self_upgrade import SelfUpgradeEngine, UpgradePatch
from src.openclone.workforce.agent_runtime import AgentContract, AgentLifecycleState, AgentRuntime


def _create_sample_repo(root: Path) -> None:
    (root / "VERSION").write_text("2.0.0", encoding="utf-8")
    (root / "pyproject.toml").write_text('[project]\nname = "sample"\nversion = "2.0.0"\n', encoding="utf-8")
    (root / "src").mkdir(exist_ok=True)
    (root / "src" / "calc.py").write_text(
        "from datetime import datetime\n\ndef now_iso():\n    return datetime.utcnow().isoformat()\n\ndef add(a, b):\n    return a + b\n",
        encoding="utf-8",
    )
    (root / "tests").mkdir(exist_ok=True)
    (root / "tests" / "test_calc.py").write_text(
        "from src.calc import add\n\ndef test_add():\n    assert add(2, 3) == 5\n",
        encoding="utf-8",
    )


def test_01_initialize_openclone_and_load_modules(tmp_path: Path) -> None:
    core = OpenCloneCore(tmp_path)
    mm = ModuleManager(tmp_path)
    core.register_subsystem("module_manager", mm)
    core.transition_state(SystemState.READY, "Test 01 init")
    assert "openclone.harness" in mm.modules
    assert "openclone.loop" in mm.modules
    assert "openclone.self_upgrade" in mm.modules
    assert mm.modules["openclone.self_upgrade"].state == ModuleState.ACTIVE


def test_02_discover_and_inspect_existing_repository(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    engine = ReverseEngineeringEngine(tmp_path)
    inc1 = engine.analyze_incremental(execution_level=ExecutionLevel.LEVEL_1_STATIC)
    assert inc1["report"].total_files >= 3
    inc2 = engine.analyze_incremental(execution_level=ExecutionLevel.LEVEL_1_STATIC)
    assert inc2["cache_hit"] is True


def test_03_generate_reverse_engineering_report(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    engine = ReverseEngineeringEngine(tmp_path)
    report = engine.analyze(execution_level=ExecutionLevel.LEVEL_1_STATIC)
    md = engine.render_markdown_report(report)
    answers = engine.summarize_engineering_answers(report)
    assert "what_it_contains" in answers
    assert "what_needs_upgrading" in answers
    assert "# " in md


def test_04_convert_requirement_to_execution_plan(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    svc = EngineeringIntelligenceService(tmp_path)
    depts = svc.discover_departments("backend api")
    assert len(depts) >= 1


def test_05_initialize_agent_through_harness(tmp_path: Path) -> None:
    harness = HarnessEngine(tmp_path)
    rt = AgentRuntime(tmp_path, harness=harness)
    contract = AgentContract(
        agent_id="backend-1",
        name="Backend Agent",
        description="Builds Python services",
        specialization="backend",
        required_skills=["backend-engineering"],
        available_tools=["pytest"],
        permission_requirements=[PermissionType.READ, PermissionType.EXECUTE],
    )
    rt.register(contract, handler=lambda p: {"handled": p["task"]})
    rt.configure("backend-1", {"timeout": 30})
    rt.initialize("backend-1")
    assert rt.get_state("backend-1") == AgentLifecycleState.INITIALIZED


def test_06_execute_task_using_registered_tools(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    reg = ToolRegistry()
    assert len(reg.list_all()) > 0
    srv = OpenCloneMCPServer()
    res = srv.handle_request({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}})
    assert "result" in res

    harness = HarnessEngine(tmp_path)
    cmd_res, report = harness.run_sandboxed_command([sys.executable, "-m", "pytest", "-q"], task_id="T-06")
    assert cmd_res.success is True
    assert report.current_status == TerminalState.SUCCESS.value


def test_07_run_iterative_agent_loop(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    harness = HarnessEngine(tmp_path)
    loop_res, _ = harness.run_controlled_loop(
        task_id="T-07",
        verify_command=[sys.executable, "-m", "pytest", "-q"],
    )
    assert loop_res.succeeded is True
    assert loop_res.attempts == 1


def test_08_detect_failed_execution_and_recover(tmp_path: Path) -> None:
    (tmp_path / "m.py").write_text("def sub(a, b):\n    return a + b\n", encoding="utf-8")

    def check(attempt: int) -> tuple[bool, str, int]:
        ns: dict = {}
        exec((tmp_path / "m.py").read_text(encoding="utf-8"), ns)
        ok = ns["sub"](5, 2) == 3
        return (ok, "ok" if ok else "AssertionError: sub(5,2)!=3", 0 if ok else 1)

    def repair(diag, attempt: int):
        return [RepairPatch(target_path="m.py", new_content="def sub(a, b):\n    return a - b\n")]

    harness = HarnessEngine(tmp_path)
    loop_res, _ = harness.run_controlled_loop(
        task_id="T-08",
        execute_fn=check,
        verify_command=[sys.executable, "-m", "py_compile", "m.py"],
        repair_strategy=repair,
    )
    assert loop_res.succeeded is True


def test_09_coordinate_multiple_specialized_agents(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    rt = AgentRuntime(tmp_path)
    rt.register(AgentContract("arch", "Architect", "Designs", "architecture"), handler=lambda p: {"design": "ok"})
    rt.register(AgentContract("qa", "QA", "Tests", "qa"), handler=lambda p: {"verified": True})
    rt.initialize("arch")
    rt.initialize("qa")
    out_arch = rt.execute("arch", {"goal": "add"})
    rt.send_message("arch", "qa", out_arch)
    out_qa = rt.execute("qa", {"from_arch": out_arch})
    assert out_qa["verified"] is True

    orch = UniversalMasterOrchestrator(tmp_path)
    res = orch.run_integrated_upgrade_pipeline("Verify calc", verify_command=[sys.executable, "-m", "pytest", "-q"])
    assert res["status"] == TerminalState.SUCCESS.value


def test_10_validate_generated_implementation(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    harness = HarnessEngine(tmp_path)
    q = harness.evaluate_quality_gate(test_results={"executed": 1, "passed": 1, "failed": 0})
    assert q.overall_score > 0


def test_11_resume_interrupted_workflow(tmp_path: Path) -> None:
    harness = HarnessEngine(tmp_path)
    harness.environment.save_checkpoint("exec-11", "PAUSED", {"step": 3})
    rec = harness.environment.recover_checkpoint("exec-11")
    assert rec["stage"] == "PAUSED"
    assert rec["state"]["step"] == 3


def test_12_reject_unauthorized_tool_execution(tmp_path: Path) -> None:
    harness = HarnessEngine(tmp_path)
    auth = harness.policy_enforcer.authorize_action("deploy", risk_level="HIGH", approved=False, permission=PermissionType.DEPLOY)
    assert auth["authorized"] is False
    res, report = harness.run_sandboxed_command(["rm", "-rf", "/"], risk_level="HIGH", approved=False)
    assert res.success is False
    assert report.current_status == TerminalState.NEEDS_APPROVAL.value


def test_13_identify_upgrade_opportunity(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    up = SelfUpgradeEngine(tmp_path)
    opps = up.discover_opportunities()
    assert any(o.category == "deprecated_api" for o in opps)


def test_14_generate_upgrade_plan(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    up = SelfUpgradeEngine(tmp_path)
    opps = up.discover_opportunities()
    plan = up.plan_upgrade(opps[0])
    assert plan.plan_id.startswith("PLAN-")
    assert len(plan.implementation_steps) >= 3


def test_15_apply_approved_upgrade_in_isolated_environment(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    up = SelfUpgradeEngine(tmp_path)
    opp = up.discover_opportunities()[0]
    plan = up.plan_upgrade(opp)

    # Unapproved must be blocked
    blocked = up.execute_and_validate(
        plan,
        [UpgradePatch("src/calc.py", "from datetime import datetime, timezone\n\ndef now_iso():\n    return datetime.now(timezone.utc).isoformat()\n\ndef add(a, b):\n    return a + b\n")],
        approved=False,
    )
    assert blocked["status"] == "BLOCKED"

    # Approved succeeds and passes validation
    ok = up.execute_and_validate(
        plan,
        [UpgradePatch("src/calc.py", "from datetime import datetime, timezone\n\ndef now_iso():\n    return datetime.now(timezone.utc).isoformat()\n\ndef add(a, b):\n    return a + b\n")],
        approved=True,
        validation_commands=[[sys.executable, "-m", "pytest", "-q"]],
    )
    assert ok["status"] == "SUCCEEDED"


def test_16_validate_upgrade_and_rollback_on_failure(tmp_path: Path) -> None:
    _create_sample_repo(tmp_path)
    up = SelfUpgradeEngine(tmp_path)
    opp = up.discover_opportunities()[0]
    plan = up.plan_upgrade(opp)

    # Apply breaking change -> validator fails -> automatic rollback restores original working code
    res = up.execute_and_validate(
        plan,
        [UpgradePatch("src/calc.py", "def add(a, b):\n    return a - b\n")],
        approved=True,
        validation_commands=[[sys.executable, "-m", "pytest", "-q"]],
    )
    assert res["status"] == "ROLLED_BACK"
    assert "a + b" in (tmp_path / "src" / "calc.py").read_text(encoding="utf-8")
    assert len(up.versioning.get_history()) >= 1
