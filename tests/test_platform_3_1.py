"""Tests for OpenClone 3.1 Design Intelligence, 21-Stage Workflow, Connections, Deploy Adapters, and Ship."""
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.deploy import (
    ConnectionManager,
    DeploymentManager,
    GitHubAdapter,
    RenderAdapter,
    VercelAdapter,
)
from src.openclone.design import DesignPlatformFacade
from src.openclone.orchestration.master_workflow import MasterWorkflowOrchestrator


def test_design_platform_generates_16_docs_and_approval_gate(tmp_path: Path):
    facade = DesignPlatformFacade(REPO_ROOT)
    out = tmp_path / "docs" / "design"
    res = facade.generate_project_design_docs(
        out,
        project_name="AcmeAnalytics",
        domain="fintech",
        objective="Real-time treasury dashboard with WCAG 2.2 AA compliance",
    )
    assert res["files_written"] == 16
    assert (out / "DESIGN_TOKENS.json").exists()
    assert "fintech" in (out / "DESIGN_BRIEF.md").read_text(encoding="utf-8")

    blocked = facade.gate.approve(approved=False)
    assert blocked["approved"] is False
    approved = facade.gate.approve(approved=True, reviewer="PrincipalDesign")
    assert approved["approved"] is True


def test_master_workflow_21_stages_agile_and_waterfall():
    wf = MasterWorkflowOrchestrator(REPO_ROOT)
    plan_agile = wf.plan("Build SaaS", methodology="agile")
    plan_wf = wf.plan("Build SaaS", methodology="waterfall")
    assert plan_agile["stage_count"] == 21
    assert plan_wf["stages"][1]["dependencies"] == [1]

    blocked = wf.execute_stage(9, approved=False)
    assert blocked.status == "BLOCKED_APPROVAL_REQUIRED"
    done = wf.execute_stage(9, approved=True)
    assert done.status == "COMPLETED"


def test_connections_github_vercel_render_and_ship(monkeypatch, tmp_path: Path):
    for var in ("GITHUB_TOKEN", "GH_TOKEN", "VERCEL_TOKEN", "RENDER_API_KEY"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setattr("shutil.which", lambda _: None)

    conns = ConnectionManager()
    assert conns.connect("github", "test-gh-token-123")["connected"] is True
    assert conns.connect("vercel", "test-vc-token-123")["connected"] is True
    assert conns.connect("render", "test-rd-token-123")["connected"] is True
    assert "test-gh-token-123" not in conns.inspect("github")["masked_token"]

    def _mock_http(method: str, url: str, headers: dict, body, timeout: float):
        if "api.github.com/user/repos" in url:
            return {"status_code": 200, "body": json.dumps([{"full_name": "MK-1603/OpenClone", "default_branch": "main"}])}
        if "api.github.com/user" in url:
            return {"status_code": 200, "body": json.dumps({"login": "mk-1603"})}
        if "api.vercel.com/v2/user" in url:
            return {"status_code": 200, "body": json.dumps({"user": {"username": "mk-1603"}})}
        if "api.render.com/v1/owners" in url:
            return {"status_code": 200, "body": json.dumps([{"owner": {"name": "OpenClone"}}])}
        return {"status_code": 404, "error": "Not found"}

    gh = GitHubAdapter(conns, http=_mock_http)
    vc = VercelAdapter(conns, http=_mock_http)
    rd = RenderAdapter(conns, http=_mock_http)

    assert gh.status()["status"] == "HEALTHY"
    assert gh.list_repositories()["repositories"][0]["full_name"] == "MK-1603/OpenClone"
    assert vc.status()["status"] == "HEALTHY"
    assert vc.deploy("production", approved=False)["blocked"] is True
    assert rd.status()["status"] == "HEALTHY"
    assert rd.deploy("production", approved=False)["blocked"] is True

    # Setup minimal workspace for DeploymentManager.ship
    (tmp_path / "package.json").write_text(json.dumps({"name": "demo", "dependencies": {"next": "15.0.0"}}), encoding="utf-8")
    (tmp_path / "render.yaml").write_text("services:\n  - type: web\n    name: api\n", encoding="utf-8")
    assert rd.validate_blueprint(tmp_path)["valid"] is True

    dm = DeploymentManager(workspace_root=tmp_path, connections=conns, github=gh, vercel=vc, render=rd)
    dry = dm.ship(target="preview", dry_run=True)
    assert dry["ok"] is True
    assert dry["dry_run"] is True

    prod_blocked = dm.ship(target="production", dry_run=False, approved_production=False)
    assert prod_blocked["blocked"] is True

    prod_ok = dm.ship(target="production", dry_run=False, approved_production=True)
    assert prod_ok["ok"] is True
    assert prod_ok["deployments"]["vercel"]["ok"] is True
    assert prod_ok["deployments"]["render"]["ok"] is True

