"""Tests for Unified Installation, Startup, State Management, Repair, Migration, and Doctor Diagnostics."""
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.lifecycle_checks import (
    CHECK_CATEGORIES,
    DiagnosticManager,
    InitializationManager,
    InstallationState,
    InstallationStateManager,
    RemediationManager,
    StartupManager,
    SystemCheckRegistry,
)


def test_fresh_install_interrupted_resume_migration_and_repair(tmp_path: Path):
    state_mgr = InstallationStateManager(tmp_path)
    assert state_mgr.detect_state() == InstallationState.NOT_INSTALLED

    # Interrupted setup
    state_mgr.save({
        "installation_id": "inst-1",
        "schema_version": "3.0.0",
        "state": InstallationState.INITIAL_SETUP_IN_PROGRESS.value,
        "setup_completed": False,
    })
    assert state_mgr.detect_state() == InstallationState.INITIAL_SETUP_IN_PROGRESS

    # Corrupted manifest
    state_mgr.manifest_path.write_text("{corrupt", encoding="utf-8")
    assert state_mgr.detect_state() == InstallationState.CONFIGURATION_INVALID

    # User project data that must be preserved by repair
    user_proj = tmp_path / "my-user-config.json"
    user_proj.write_text('{"keep": true}', encoding="utf-8")

    # Run setup & verify manifest transitions to NORMAL_OPERATION
    init_res = InitializationManager(tmp_path).run_setup()
    assert init_res["manifest"]["setup_completed"] is True
    assert state_mgr.detect_state() == InstallationState.NORMAL_OPERATION
    assert user_proj.read_text(encoding="utf-8") == '{"keep": true}'

    # Subsequent startup is fast and returns minimal welcome without warning
    st = StartupManager(tmp_path).startup()
    assert st["state"] == InstallationState.NORMAL_OPERATION.value
    assert "Welcome to OpenClone." in st["welcome"]
    assert st["warning"] == ""
    assert st["duration_ms"] < 2000

    # Schema upgrade migration
    m = state_mgr.load()
    m["schema_version"] = "2.0.0"
    state_mgr.save(m)
    assert state_mgr.detect_state() == InstallationState.UPGRADE_REQUIRED
    rep = RemediationManager(tmp_path).repair()
    assert rep["action"] == "migrated"
    assert state_mgr.detect_state() == InstallationState.NORMAL_OPERATION


def test_doctor_categories_missing_optional_providers_and_cli(capsys, tmp_path: Path, monkeypatch):
    for var in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY", "KIMI_API_KEY", "DASHSCOPE_API_KEY", "DATABASE_URL"):
        monkeypatch.delenv(var, raising=False)

    reg = SystemCheckRegistry()
    assert len(CHECK_CATEGORIES) == 14
    assert len(reg.list_all()) >= 14

    # Missing optional providers do NOT fail doctor
    doc = DiagnosticManager(tmp_path).run_doctor(full=True, verbose=True)
    assert doc["summary"]["healthy"] is True
    assert doc["summary"]["counts"]["WARN"] >= 1

    # Broken .mcp.json detected accurately
    (tmp_path / ".mcp.json").write_text("{invalid-json", encoding="utf-8")
    mcp_doc = DiagnosticManager(tmp_path).run_doctor(category="integrations")
    assert mcp_doc["summary"]["checks"][0]["status"] == "FAIL"
