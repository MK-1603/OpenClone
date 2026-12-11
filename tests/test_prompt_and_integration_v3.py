"""Comprehensive tests for Prompt Validation, Agent Assignment, Persistence, and Integration Health."""
import json
from pathlib import Path
import sys
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.intelligence.integration_health import (
    IntegrationHealthService,
    ProviderHealthStatus,
)
from src.openclone.intelligence.prompt_engine import (
    PromptBuilder,
    PromptExecutionEngine,
    PromptOptimizer,
    PromptRegistry,
)


def test_prompt_builder_strict_validation_and_category_checks(tmp_path: Path):
    reg = PromptRegistry(storage_path=tmp_path / "prompts.json")
    builder = PromptBuilder(registry=reg, workspace_root=REPO_ROOT)

    # Invalid kebab-case ID
    with pytest.raises(ValueError, match="kebab-case"):
        builder.build(
            prompt_id="Invalid ID!",
            name="Valid Name",
            objective="Build a clean REST API with tests",
            register=True,
        )

    # Short/empty objective
    with pytest.raises(ValueError, match="Objective"):
        builder.build(
            prompt_id="valid-id",
            name="Valid Name",
            objective="fix",
            register=True,
        )

    # Invalid category
    with pytest.raises(ValueError, match="Unknown category"):
        builder.build(
            prompt_id="valid-id",
            name="Valid Name",
            objective="Build a clean REST API with tests",
            task_category="nonexistent-category",
            register=True,
        )

    # Contradictory instructions
    with pytest.raises(ValueError, match="Contradictory"):
        builder.build(
            prompt_id="valid-id",
            name="Valid Name",
            objective="Build a clean REST API with tests",
            instructions=["Do not modify files", "Rewrite everything from scratch"],
            register=True,
        )

    # Valid creation + duplicate rejection
    built = builder.build(
        prompt_id="api-health-task",
        name="API Health Task",
        objective="Design FastAPI healthcheck endpoint\nwith pytest coverage",
        task_category="backend-engineering",
        register=True,
    )
    assert built["template"].prompt_id == "api-health-task"

    with pytest.raises(ValueError, match="Duplicate prompt_id"):
        builder.build(
            prompt_id="api-health-task",
            name="Duplicate Task",
            objective="Design FastAPI healthcheck endpoint with pytest coverage",
            task_category="backend-engineering",
            register=True,
        )


def test_prompt_persistence_lifecycle_and_agent_compatibility(tmp_path: Path):
    store = tmp_path / "prompts.json"
    reg1 = PromptRegistry(storage_path=store)
    builder = PromptBuilder(registry=reg1, workspace_root=REPO_ROOT)

    # Incompatible agent rejected
    with pytest.raises(ValueError, match="Incompatible"):
        builder.build(
            prompt_id="agent-check-task",
            name="Agent Check",
            objective="Implement backend service with tests",
            assigned_agents=["fake-nonexistent-agent"],
            strict=True,
        )

    # Compatible agent accepted & justified
    built = builder.build(
        prompt_id="persisted-task",
        name="Persisted Task",
        objective="Audit backend API routes and write tests",
        task_category="backend-engineering",
        assigned_agents=["git-agent"],
        register=True,
    )
    assert built["agent_recommendations"][0]["compatible"] is True
    assert "reason" in built["agent_recommendations"][0]

    # Update, duplicate, archive, and reload from disk
    updated = reg1.update("persisted-task", name="Persisted Task v2")
    assert updated.version == "1.0.1"
    dup = reg1.duplicate("persisted-task", "persisted-task-copy")
    assert dup.prompt_id == "persisted-task-copy"
    reg1.archive("persisted-task-copy")

    reg2 = PromptRegistry(storage_path=store)
    assert reg2.get("persisted-task").name == "Persisted Task v2"
    active_ids = {t.prompt_id for t in reg2.list_all()}
    assert "persisted-task-copy" not in active_ids


def test_prompt_optimizer_preserves_original_and_execution_checks_provider():
    orig = "Maybe do some stuff"
    opt = PromptOptimizer().analyze(orig)
    assert opt["original_prompt"] == orig
    assert opt["revised_prompt"] != orig
    assert len(opt["detected_problems"]) >= 1

    # Unconfigured external provider never pretends AI response was generated
    exec_res = PromptExecutionEngine().execute("Build API", provider="openai")
    assert exec_res["status"] == "provider_unavailable"
    assert exec_res["output"] == ""


def test_integration_health_providers_mcp_and_plugins(monkeypatch, tmp_path: Path):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-placeholder-token")

    def _fake_http(url: str, headers: dict, timeout: float):
        if "anthropic" in url:
            return {"status_code": 401, "error": "HTTP 401"}
        return {"status_code": 200, "body": json.dumps({"models": [{"name": "llama3"}]})}

    svc = IntegrationHealthService(workspace_root=tmp_path, http_get=_fake_http)
    provs = {p["id"]: p for p in svc.check_providers(probe=True)}
    assert provs["openai"]["status"] == ProviderHealthStatus.NOT_CONFIGURED.value
    assert provs["anthropic"]["status"] == ProviderHealthStatus.AUTH_FAILED.value

    # Missing .mcp.json -> NOT_CONFIGURED; broken plugin manifest -> DEGRADED
    assert svc.check_mcp_servers()["status"] == "NOT_CONFIGURED"
    (tmp_path / "plugin.json").write_text(
        json.dumps({"name": "broken", "version": "1.0.0", "skills": ["skills/does-not-exist"]}),
        encoding="utf-8",
    )
    plug = svc.check_plugins()
    assert plug["status"] == "DEGRADED"
    assert any("missing skill path" in e for e in plug["errors"])

    # Real repo MCP & plugins check
    real_svc = IntegrationHealthService(workspace_root=REPO_ROOT)
    assert real_svc.check_mcp_servers()["status"] == "HEALTHY"
    assert real_svc.check_plugins()["status"] == "HEALTHY"
