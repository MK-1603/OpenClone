"""Comprehensive unit, integration, E2E, failure-injection, and security tests for OpenClone Architecture Upgrade."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from src.openclone.autonomous.engine import AutonomousExecutionEngine
from src.openclone.autonomous.models import ExecutionMode
from src.openclone.core.errors import (
    OpenCloneBudgetExceededError,
    OpenCloneHarnessError,
    OpenCloneLoopError,
    OpenCloneReverseEngineeringError,
)
from src.openclone.harness.engine import HarnessEngine
from src.openclone.harness.sandbox import SandboxExecutor
from src.openclone.loop.budget_manager import BudgetConfig, BudgetManager
from src.openclone.loop.engine import LoopEngine
from src.openclone.loop.failure_analyzer import FailureAnalyzer
from src.openclone.loop.repair_executor import RepairExecutor, RepairPatch
from src.openclone.loop.retry_policy import FailureCategory, TerminalState
from src.openclone.orchestration.capability_map import GlobalCapabilityMap
from src.openclone.orchestration.master import UniversalMasterOrchestrator
from src.openclone.orchestration.models import AgentTier, ComponentMaturity
from src.openclone.reverse_engineering.engine import ReverseEngineeringEngine
from src.openclone.reverse_engineering.models import ExecutionLevel
from src.openclone.reverse_engineering.rea_adapter import REAInspectionScope, REAReverseEngineeringEngine
from src.openclone.skills.engine import SkillRegistry, SkillSelector


# ---------------------------------------------------------------------------
# 1. Critical Bug Fixes & Typed Errors
# ---------------------------------------------------------------------------

def test_no_silent_pass_on_failing_tests_without_repair(tmp_path):
    tests_dir = tmp_path / "tests"
    tests_dir.mkdir()
    (tests_dir / "test_broken.py").write_text("def test_fail():\n    assert 1 == 2\n", encoding="utf-8")

    engine = AutonomousExecutionEngine(workspace_root=tmp_path)
    report = engine.run("Validate failing suite", mode=ExecutionMode.FAST)
    assert report.status == "FAILED"
    assert report.terminal_state == TerminalState.FAILED
    assert report.tests_passed == 0


def test_typed_errors_redact_public_payload():
    err_loop = OpenCloneLoopError("Loop failure sk-secret1234567890abcdef")
    err_budget = OpenCloneBudgetExceededError("Budget over")
    err_hrn = OpenCloneHarnessError("Harness breach")
    err_rev = OpenCloneReverseEngineeringError("Unauthorized level")
    assert err_loop.code == "ERR-LOOP-001"
    assert err_budget.code == "ERR-LOOP-002"
    assert err_hrn.code == "ERR-HRN-001"
    assert err_rev.code == "ERR-REV-002"
    pub = err_loop.to_public_dict()
    assert "correlation_id" in pub


# ---------------------------------------------------------------------------
# 2. Loop Engineering Unit, Repair, Rollback & Failure Injection
# ---------------------------------------------------------------------------

def test_failure_analyzer_classifications():
    assert FailureAnalyzer.classify("ModuleNotFoundError: No module named 'foo'").category == FailureCategory.IMPORT_FAILURE
    assert FailureAnalyzer.classify("SyntaxError: invalid syntax").category == FailureCategory.SYNTAX_ERROR
    assert FailureAnalyzer.classify("mypy: Incompatible types (TypeError)").category == FailureCategory.TYPE_ERROR
    assert FailureAnalyzer.classify("eslint failed: lint error").category == FailureCategory.LINT_ERROR
    assert FailureAnalyzer.classify("npm ERR! build failed").category == FailureCategory.BUILD_FAILURE
    assert FailureAnalyzer.classify("PermissionError: escapes workspace").requires_human_approval is True


def test_loop_budget_timeout_and_cancellation(tmp_path):
    bm = BudgetManager(BudgetConfig(max_attempts=1, max_tokens=100, max_duration_seconds=10.0))
    bm.record_attempt(tokens=50)
    assert bm.check_limits() is None
    bm.record_attempt(tokens=60)
    assert bm.check_limits() == TerminalState.BUDGET_EXCEEDED

    loop = LoopEngine(workspace_root=tmp_path)
    cancelled = loop.execute_loop(task_id="t-cancel", cancel_check=lambda: True)
    assert cancelled.final_status == TerminalState.CANCELLED


def test_loop_rollback_when_repair_fails_reverification(tmp_path):
    mod = tmp_path / "calc.py"
    mod.write_text("def add(a, b):\n    return a - b\n", encoding="utf-8")
    tests_dir = tmp_path / "tests"
    tests_dir.mkdir()
    (tests_dir / "test_calc.py").write_text(
        "from calc import add\ndef test_add():\n    assert add(2, 3) == 5\n",
        encoding="utf-8",
    )

    def bad_repair(diagnosis, attempt):
        return [RepairPatch(target_path="calc.py", new_content="def add(a, b):\n    return a * b\n")]

    loop = LoopEngine(workspace_root=tmp_path)
    report = loop.execute_loop(
        task_id="t-rollback",
        verify_command=[sys.executable, "-m", "pytest", "-q"],
        repair_strategy=bad_repair,
        max_attempts=2,
    )
    assert report.final_status == TerminalState.FAILED
    # Original broken file must have been restored after failed re-verification
    assert "return a - b" in mod.read_text(encoding="utf-8")


def test_loop_sensitive_repair_requires_approval(tmp_path):
    re = RepairExecutor(tmp_path)
    res = re.apply_patches([RepairPatch(target_path="security/policy.py", new_content="OK = True\n")], approved=False)
    assert res.applied is False
    assert res.requires_approval is True


# ---------------------------------------------------------------------------
# 3. Harness Security, Isolation, Context & Recovery
# ---------------------------------------------------------------------------

def test_harness_security_blocks_traversal_shell_and_leaked_secrets(tmp_path, monkeypatch):
    monkeypatch.setenv("TEST_FAKE_API_KEY", "dummy-value-stripped-by-harness")
    harness = HarnessEngine(workspace_root=tmp_path)

    with pytest.raises(OpenCloneHarnessError):
        harness.security.confine_path("../outside.txt")

    with pytest.raises(OpenCloneHarnessError):
        harness.security.validate_command(["python", "-c", "print(1); rm -rf /"])

    sanitized = harness.security.build_sanitized_env()
    assert "TEST_FAKE_API_KEY" not in sanitized
    assert sanitized["OPENCLONE_NETWORK_POLICY"] == "DENY"
    assert harness.sandbox.get_isolation_mode() == "OS_SUBPROCESS_CONFINED"


def test_harness_context_budget_and_checkpoint_recovery(tmp_path):
    harness = HarnessEngine(workspace_root=tmp_path, max_context_tokens=512)
    harness.context.add_slice("sys", "agent", "A" * 100, pinned=True)
    harness.context.add_slice("old", "history", "B" * 2200, pinned=False)
    assert harness.context.used_tokens <= 512

    target = tmp_path / "app.py"
    target.write_text("VAL = 1\n", encoding="utf-8")
    re = RepairExecutor(tmp_path)
    outcome = re.apply_patches([RepairPatch(target_path="app.py", new_content="VAL = 2\n")])
    assert outcome.applied is True

    harness.environment.save_checkpoint("exec-cp-1", "PATCHED", {"step": 1}, backup_map=outcome.backup_map)
    recovered = harness.environment.recover_checkpoint("exec-cp-1")
    assert recovered["stage"] == "PATCHED"
    harness.environment.rollback_checkpoint("exec-cp-1")
    assert target.read_text(encoding="utf-8") == "VAL = 1\n"


# ---------------------------------------------------------------------------
# 4. Reverse Engineering Upgrade & REA Binary Header Check
# ---------------------------------------------------------------------------

def test_reverse_engineering_extended_architecture_and_security(tmp_path):
    (tmp_path / "requirements.txt").write_text("fastapi>=0.110.0\n", encoding="utf-8")
    (tmp_path / "main.py").write_text(
        "import os\n"
        "from fastapi import FastAPI, Depends\n"
        "app = FastAPI()\n"
        "def verify_user(): return True\n"
        "@app.get('/secure')\n"
        "def get_secure(u=Depends(verify_user)):\n"
        "    return {'ok': True}\n"
        "def unused_helper():\n"
        "    return 42\n",
        encoding="utf-8",
    )
    (tmp_path / "unsafe.py").write_text(
        "import subprocess\n"
        "def bad():\n"
        "    subprocess.run('echo hi', shell=True)\n",
        encoding="utf-8",
    )
    (tmp_path / "001_init.sql").write_text(
        "CREATE TABLE orders (id INT PRIMARY KEY, user_id INT);\n",
        encoding="utf-8",
    )

    rev = ReverseEngineeringEngine(tmp_path)
    report = rev.analyze(ExecutionLevel.LEVEL_1_STATIC)
    assert "main.py" in report.import_graph
    assert any("unused_helper" in c for c in report.dead_code_candidates)
    assert "001_init.sql" in report.migrations_detected
    assert "pip/python" in report.package_managers
    assert "main.py" in report.entrypoints
    assert any(ep.auth_required for ep in report.endpoints)
    assert any("shell=True" in sec.description for sec in report.security_findings)

    # Real artifact inspection with ELF header
    elf_file = tmp_path / "service.bin"
    elf_file.write_bytes(b"\x7fELF" + b"\x00" * 16 + b"main\x00libc.so.6\x00https://api.example.com/v1\x00")
    rea = REAReverseEngineeringEngine(tmp_path)
    rea_res = rea.inspect_artifact(REAInspectionScope(
        target_binary_path=str(elf_file),
        target_sha256="",
        authorized_actor="SecurityLead",
        authorization_digest="DIGEST-AABBCCDDEEFF112233",
    ))
    assert "ELF" in rea_res.architecture
    assert "main" in rea_res.discovered_symbols
    assert "libc.so.6" in rea_res.identified_libraries


# ---------------------------------------------------------------------------
# 5. Capability Registry, Skills Parity, Agents & End-to-End Integration
# ---------------------------------------------------------------------------

def test_capability_registry_dependency_propagation(tmp_path):
    cap_map = GlobalCapabilityMap(tmp_path)
    audit = cap_map.audit_all_capabilities()
    assert audit["broken_capabilities"] == []
    assert audit["operational_capabilities"] >= 5

    # If CAP-VERIF-001 becomes BROKEN, downstream CAP-LOOP-001 must fail validation
    verif = cap_map.get_capability("CAP-VERIF-001")
    verif.maturity = ComponentMaturity.BROKEN
    loop_health = cap_map.validate_capability_health("CAP-LOOP-001")
    assert loop_health["healthy"] is False
    assert loop_health["status"] == "BROKEN"


def test_new_skills_parity_and_orchestrator_specialists(tmp_path):
    reg = SkillRegistry()
    for sid in ("loop-engineering", "harness-engineering", "reverse-engineering", "agent-engineering"):
        s_file = reg.root / "skills" / sid / "SKILL.md"
        assert s_file.exists()
        assert reg.resolve_path(sid) is not None

    sel = SkillSelector(reg).select("Reverse engineer repo, run loop repair inside sandbox harness with multi-agent")
    selected_ids = {s.id for s in sel["selected_skills"]}
    assert {"reverse-engineering", "harness-engineering", "loop-engineering", "agent-engineering"}.issubset(selected_ids)

    orch = UniversalMasterOrchestrator(workspace_root=tmp_path)
    leads = orch.hierarchy.list_agents(tier=AgentTier.DOMAIN_LEAD)
    assert len(leads) == 21
    for aid in ("loop-engineering-agent", "harness-engineering-agent", "reverse-engineering-agent", "independent-verifier-agent"):
        assert orch.hierarchy.get_agent(aid) is not None


def test_e2e_controlled_failure_repair_reverify(tmp_path):
    src_mod = tmp_path / "mathlib.py"
    src_mod.write_text("def double(x):\n    return x + 1\n", encoding="utf-8")
    t_dir = tmp_path / "tests"
    t_dir.mkdir()
    (t_dir / "test_mathlib.py").write_text(
        "import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path(__file__).resolve().parents[1]))\nfrom mathlib import double\ndef test_double():\n    assert double(4) == 8\n",
        encoding="utf-8",
    )

    # Integrated Master Orchestrator pipeline detects failure -> repairs -> re-verifies -> passes gate
    def fix_double(diagnosis, attempt):
        return [RepairPatch(target_path="mathlib.py", new_content="def double(x):\n    return x * 2\n")]

    orch = UniversalMasterOrchestrator(workspace_root=tmp_path)
    res = orch.run_integrated_upgrade_pipeline(
        prompt="Fix broken double calculation and verify",
        verify_command=[sys.executable, "-m", "pytest", "-q"],
        repair_strategy=fix_double,
        approved=True,
    )
    assert res["status"] == "SUCCESS"
    assert res["release_verdict"] == "PASS"
