"""Integration tests for OpenClone Git Agent using real temporary Git repositories."""
import json
import subprocess
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.git_agent import GitAgent, ValidationProfile
from src.openclone.intelligence.agent_registry import AgentRegistry


def _git(cwd: Path, *args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=str(cwd), stdin=subprocess.DEVNULL, capture_output=True, text=True, check=True)
    return proc.stdout.strip()


def _init_repo(tmp_path: Path, name: str = "demo-repo") -> Path:
    repo = tmp_path / name
    repo.mkdir()
    _git(repo, "init", "-b", "main")
    _git(repo, "config", "user.email", "dev@openclone.local")
    _git(repo, "config", "user.name", "OpenClone Dev")
    (repo / "README.md").write_text("# Demo\n", encoding="utf-8")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-m", "chore: initial commit")
    return repo


def test_git_agent_registered_in_agent_registry():
    reg = AgentRegistry()
    ag = reg.get("git-agent")
    assert ag is not None
    assert ag.id == "git-agent"
    assert "git_inspection" in ag.capabilities


def test_repo_inspection_changes_review_validation_and_approval_gated_commit(tmp_path: Path):
    repo = _init_repo(tmp_path)
    agent = GitAgent(repo)

    overview = agent.repository.inspect()
    assert overview.is_repo is True
    assert overview.branch == "main"
    assert overview.working_tree_state == "CLEAN"

    # Introduce an untracked debug file and sensitive .env
    (repo / "src").mkdir()
    app_file = repo / "src" / "app.py"
    app_file.write_text("def run():\n    breakpoint()\n    return 1\n", encoding="utf-8")
    _git(repo, "add", "src/app.py")

    review = agent.reviewer.review(staged_only=True)
    assert any("Debug statement" in f["finding"] for f in review["findings"])

    # Clean file + approval gate
    app_file.write_text("def run():\n    return 1\n", encoding="utf-8")
    _git(repo, "add", "src/app.py")

    val = agent.validator.validate(ValidationProfile.QUICK, staged_only=True)
    assert val["passed"] is True

    suggestion = agent.commits.suggest_message(staged_only=True)
    assert suggestion["suggested_message"].startswith("feat:")

    blocked = agent.commits.create_commit(suggestion["suggested_message"], approved=False)
    assert blocked["ok"] is False
    assert blocked["blocked"] is True

    committed = agent.commits.create_commit(suggestion["suggested_message"], approved=True)
    assert committed["ok"] is True
    assert committed["committed"] is True


def test_branches_remotes_conflicts_and_release_guards(tmp_path: Path):
    remote_bare = tmp_path / "remote.git"
    remote_bare.mkdir()
    _git(remote_bare, "init", "--bare", "-b", "main")

    repo = _init_repo(tmp_path, "work")
    _git(repo, "remote", "add", "origin", str(remote_bare))

    agent = GitAgent(repo)

    # Push blocked without approval; with approval either succeeds or reports sandbox MSYS2 error cleanly
    blocked_push = agent.remotes.push(approved=False)
    assert blocked_push["blocked"] is True
    ok_push = agent.remotes.push(approved=True)
    assert ok_push["ok"] is True or "0xC0000022" in ok_push.get("output", ""), ok_push

    # Force push blocked
    force_blocked = agent.remotes.push(approved=True, force=True)
    assert force_blocked["blocked"] is True

    # Branch create, switch, unmerged delete guard
    assert agent.branches.create_branch("feature/test")["ok"] is True
    (repo / "feat.txt").write_text("feature work\n", encoding="utf-8")
    _git(repo, "add", "feat.txt")
    _git(repo, "commit", "-m", "feat: add feat.txt")
    assert agent.branches.switch_branch("main")["ok"] is True

    del_no_approval = agent.branches.delete_branch("feature/test", approved=False)
    assert del_no_approval["blocked"] is True
    del_unmerged = agent.branches.delete_branch("feature/test", approved=True, force=False)
    assert del_unmerged["blocked"] is True
    assert del_unmerged["unmerged"] is True

    # Merge conflict detection
    (repo / "conflict.txt").write_text("main version\n", encoding="utf-8")
    _git(repo, "add", "conflict.txt")
    _git(repo, "commit", "-m", "chore: main conflict.txt")
    _git(repo, "checkout", "feature/test")
    (repo / "conflict.txt").write_text("feature version\n", encoding="utf-8")
    _git(repo, "add", "conflict.txt")
    _git(repo, "commit", "-m", "feat: branch conflict.txt")
    _git(repo, "checkout", "main")

    merge_proc = subprocess.run(["git", "merge", "feature/test"], cwd=str(repo), stdin=subprocess.DEVNULL, capture_output=True, text=True)
    assert merge_proc.returncode != 0
    conflicts = agent.conflicts.inspect_conflicts()
    assert conflicts["has_conflicts"] is True
    assert conflicts["conflicted_files"][0]["file"] == "conflict.txt"
    _git(repo, "merge", "--abort")

    # Release inspection & approval-gated tagging
    rel = agent.release.inspect_release()
    assert rel["branch"] == "main"
    assert "Release Notes" in agent.release.generate_notes()
    tag_blocked = agent.release.create_tag("v1.0.0", approved=False)
    assert tag_blocked["blocked"] is True
    tag_ok = agent.release.create_tag("v1.0.0", approved=True)
    assert tag_ok["ok"] is True

    # Error diagnosis
    diag = agent.conflicts.diagnose_git_error("fatal: Unable to create '.git/index.lock': File exists")
    assert diag["category"] == "lock_file"

