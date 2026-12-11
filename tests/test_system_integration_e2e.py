"""Phase 11 — Complete System Integration Tests (8 End-to-End Workflows)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from src.openclone.core.errors import OpenCloneHarnessError
from src.openclone.engineering.service import EngineeringIntelligenceService
from src.openclone.harness.engine import HarnessEngine
from src.openclone.intelligence.tool_registry import ToolRegistry
from src.openclone.loop.repair_executor import RepairPatch
from src.openclone.loop.retry_policy import TerminalState
from src.openclone.mcp import server as mcp_server
from src.openclone.orchestration.master import UniversalMasterOrchestrator
from src.openclone.reverse_engineering.engine import ReverseEngineeringEngine
from src.openclone.reverse_engineering.models import ExecutionLevel


def _seed_sample_project(root: Path) -> None:
    (root / "app.py").write_text(
        "def add(a: int, b: int) -> int:\n    return a + b\n",
        encoding="utf-8",
    )
    (root / "tests").mkdir(exist_ok=True)
    (root / "tests" / "test_app.py").write_text(
        "from app import add\n\ndef test_add():\n    assert add(2, 3) == 5\n",
        encoding="utf-8",
    )


def test_1_repo_inspection_to_architecture_report(tmp_path: Path) -> None:
    _seed_sample_project(tmp_path)
    engine = ReverseEngineeringEngine(tmp_path)
    report = engine.analyze(execution_level=ExecutionLevel.LEVEL_1_STATIC)
    md = engine.render_markdown_report(report)
    assert report.total_files >= 2
    assert "python" in report.languages
    assert "# " in md


def test_2_requirement_context_planning_execution_evaluation(tmp_path: Path) -> None:
    _seed_sample_project(tmp_path)
    svc = EngineeringIntelligenceService(tmp_path)
    depts = svc.discover_departments("backend api")
    assert len(depts) >= 1

    harness = HarnessEngine(tmp_path)
    harness.context.add_slice("req-1", "task", "Verify add() implementation", pinned=True)
    res, report = harness.run_sandboxed_command(
        [sys.executable, "-m", "pytest", "-q"],
        task_id="T-INT-2",
    )
    assert res.success is True
    assert report.current_status == TerminalState.SUCCESS.value

    quality = harness.evaluate_quality_gate(test_results={"executed": 1, "passed": 1, "failed": 0})
    assert quality.overall_score > 0


def test_3_agent_tool_registry_to_mcp_execution() -> None:
    registry = ToolRegistry()
    assert len(registry.list_all()) > 0
    srv = mcp_server.OpenCloneMCPServer()
    resp = srv.handle_request({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}})
    assert "result" in resp
    tools = resp["result"]["tools"]
    assert any(t["name"] == "openclone_get_status" for t in tools)

    status_resp = srv.handle_request({
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/call",
        "params": {"name": "openclone_get_status", "arguments": {}},
    })
    assert "result" in status_resp


def test_4_failed_execution_error_analysis_retry_evaluation(tmp_path: Path) -> None:
    (tmp_path / "buggy.py").write_text("def mul(a, b):\n    return a + b\n", encoding="utf-8")

    def run_check(attempt: int) -> tuple[bool, str, int]:
        ns: dict = {}
        exec((tmp_path / "buggy.py").read_text(encoding="utf-8"), ns)
        ok = ns["mul"](3, 4) == 12
        return (ok, "ok" if ok else "AssertionError: mul(3, 4) != 12", 0 if ok else 1)

    def fix(diag, attempt: int):
        return [RepairPatch(target_path="buggy.py", new_content="def mul(a, b):\n    return a * b\n")]

    harness = HarnessEngine(tmp_path)
    loop_res, exec_report = harness.run_controlled_loop(
        task_id="T-INT-4",
        execute_fn=run_check,
        verify_command=[sys.executable, "-m", "py_compile", "buggy.py"],
        repair_strategy=fix,
    )
    assert loop_res.succeeded is True
    assert exec_report.current_status == TerminalState.SUCCESS.value


def test_5_multi_agent_orchestration_integration_validation(tmp_path: Path) -> None:
    _seed_sample_project(tmp_path)
    orch = UniversalMasterOrchestrator(workspace_root=tmp_path)
    res = orch.run_integrated_upgrade_pipeline(
        prompt="Verify sample app",
        verify_command=[sys.executable, "-m", "pytest", "-q"],
    )
    assert res["status"] == TerminalState.SUCCESS.value
    assert "reverse_engineering" in res
    assert "loop_report" in res


def test_6_code_modification_tests_security_completion_report(tmp_path: Path) -> None:
    _seed_sample_project(tmp_path)
    harness = HarnessEngine(tmp_path)
    harness.attach_memory_context("add function")
    res, report = harness.run_sandboxed_command(
        [sys.executable, "-m", "pytest", "-q"],
        task_id="T-INT-6",
    )
    assert res.success is True
    assert "Execution Report" in report.to_markdown()


def test_7_interrupted_workflow_state_recovery_resume(tmp_path: Path) -> None:
    harness = HarnessEngine(tmp_path)
    harness.environment.save_checkpoint("exec-recover-1", "INTERRUPTED", {"step": 2, "task": "T-INT-7"})
    loaded = harness.environment.recover_checkpoint("exec-recover-1")
    assert loaded is not None
    assert loaded["stage"] == "INTERRUPTED"
    assert loaded["state"]["step"] == 2


def test_8_unauthorized_tool_request_safe_rejection(tmp_path: Path) -> None:
    harness = HarnessEngine(tmp_path)
    res, report = harness.run_sandboxed_command(
        ["rm", "-rf", "/"],
        task_id="T-INT-8",
        risk_level="HIGH",
        approved=False,
    )
    assert res.success is False
    assert report.current_status == TerminalState.NEEDS_APPROVAL.value

    try:
        harness.sandbox.run(["curl", "https://example.com"], approved=False)
        assert False, "Expected OpenCloneHarnessError"
    except OpenCloneHarnessError:
        pass
