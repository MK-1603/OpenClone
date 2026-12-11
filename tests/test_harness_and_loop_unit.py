"""Unit tests for OpenClone Harness Engineering and Loop Engineering subsystems."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

from src.openclone.core.errors import OpenCloneHarnessError
from src.openclone.harness.context_manager import ContextManager
from src.openclone.harness.engine import HarnessEngine
from src.openclone.harness.policy import HarnessPolicyConfig, HarnessPolicyEnforcer
from src.openclone.harness.security import HarnessSecurityPolicy
from src.openclone.loop.budget_manager import BudgetConfig, BudgetManager
from src.openclone.loop.controller import LoopController
from src.openclone.loop.failure_analyzer import FailureAnalyzer
from src.openclone.loop.repair_executor import RepairExecutor, RepairPatch
from src.openclone.loop.retry_policy import FailureCategory, RetryPolicy, TerminalState


def test_harness_security_blocks_path_escape_and_shell_metachar(tmp_path: Path) -> None:
    policy = HarnessSecurityPolicy(workspace_root=tmp_path)
    with pytest.raises(OpenCloneHarnessError):
        policy.confine_path(tmp_path.parent / "outside.txt")
    with pytest.raises(OpenCloneHarnessError):
        policy.validate_command(["python", "-c", "print(1); rm -rf /"])
    with pytest.raises(OpenCloneHarnessError):
        policy.validate_command(["curl", "https://example.com"], approved=False)


def test_harness_policy_enforcer_requires_approval_for_high_risk(tmp_path: Path) -> None:
    enforcer = HarnessPolicyEnforcer(tmp_path, HarnessPolicyConfig())
    denied = enforcer.authorize_action("deploy", risk_level="HIGH", approved=False)
    assert denied["authorized"] is False
    assert denied["requires_approval"] is True

    allowed = enforcer.authorize_action("deploy", risk_level="HIGH", approved=True)
    assert allowed["authorized"] is True


def test_context_manager_evicts_unpinned_slices_only() -> None:
    cm = ContextManager(max_context_tokens=512)
    cm.add_slice("pin-1", "task", "A" * 400, pinned=True)
    cm.add_slice("unpin-1", "history", "B" * 1600, pinned=False)
    cm.add_slice("unpin-2", "history", "C" * 1600, pinned=False)
    snap = cm.snapshot()
    assert snap["used_tokens"] <= 512
    assert any(s.slice_id == "pin-1" for s in cm._slices)


def test_harness_engine_runs_sandboxed_command_and_persists_report(tmp_path: Path) -> None:
    harness = HarnessEngine(workspace_root=tmp_path)
    res, report = harness.run_sandboxed_command(
        [sys.executable, "-c", "print('harness-ok')"],
        task_id="T-UNIT-1",
    )
    assert res.success is True
    assert "harness-ok" in res.stdout
    assert report.current_status == TerminalState.SUCCESS.value
    assert (tmp_path / ".openclone" / "telemetry" / f"{report.execution_id}.json").is_file()


def test_budget_manager_and_retry_policy_bounds() -> None:
    bm = BudgetManager(BudgetConfig(max_attempts=2, max_tokens=500))
    bm.record_attempt(tokens=300, tool_calls=1)
    assert bm.check_limits() is None
    bm.record_attempt(tokens=300, tool_calls=1)
    assert bm.check_limits() == TerminalState.BUDGET_EXCEEDED

    rp = RetryPolicy(max_attempts=3)
    assert rp.can_retry(1, FailureCategory.TEST_FAILURE) is True
    assert rp.can_retry(1, FailureCategory.SECURITY_FAILURE) is False


def test_repair_executor_validates_ast_and_protects_sensitive_paths(tmp_path: Path) -> None:
    executor = RepairExecutor(tmp_path)
    sensitive = executor.apply_patches(
        [RepairPatch(target_path=".env", new_content="SECRET=1")],
        approved=False,
    )
    assert sensitive.applied is False
    assert sensitive.requires_approval is True

    with pytest.raises(SyntaxError):
        executor.apply_patches([RepairPatch(target_path="bad.py", new_content="def broken(:\n")])


def test_loop_controller_recovers_with_bounded_repair(tmp_path: Path) -> None:
    target = tmp_path / "calc.py"
    target.write_text("def add(a, b):\n    return a - b\n", encoding="utf-8")

    def verify_fn(attempt: int) -> tuple[bool, str, int]:
        ns: dict = {}
        exec(target.read_text(encoding="utf-8"), ns)
        ok = ns["add"](2, 3) == 5
        return (ok, "ok" if ok else "AssertionError: 2+3 != 5", 0 if ok else 1)

    def repair_fn(diag, attempt: int):
        return [RepairPatch(target_path="calc.py", new_content="def add(a, b):\n    return a + b\n")]

    controller = LoopController(workspace_root=tmp_path, task_id="T-LOOP-REPAIR")
    report = controller.run(
        execute_fn=verify_fn,
        verify_command=[sys.executable, "-m", "py_compile", "calc.py"],
        repair_strategy=repair_fn,
    )
    assert report.succeeded is True
    assert report.final_status == TerminalState.SUCCESS


def test_sandbox_container_argv_and_isolation_mode(tmp_path: Path) -> None:
    policy = HarnessSecurityPolicy(workspace_root=tmp_path, allow_network=False)
    from src.openclone.harness.sandbox import SandboxExecutor
    sb = SandboxExecutor(policy, prefer_container=False)
    assert sb.get_isolation_mode() == "OS_SUBPROCESS_CONFINED"
    cmd = sb.build_container_argv(["pytest", "-q"], tmp_path, runtime_bin="docker")
    assert cmd[:6] == [
        "docker",
        "run",
        "--rm",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges",
        "--network=none",
    ]
    assert "pytest" in cmd
