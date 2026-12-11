"""Tests for GitHub, Chrome BrowserManager, Sign in with ChatGPT, OpenAI API, and Credential Security."""
from __future__ import annotations

import base64
import json
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List

import pytest

from src.openclone.accounts.browser import BrowserLauncher, BrowserManager, BrowserURLValidator, ChromeDetector
from src.openclone.accounts.chatgpt import ChatGPTAuthManager, LoopbackResult
from src.openclone.accounts.commands import handle_browser_command, handle_chatgpt_command, handle_github_command, handle_openai_command
from src.openclone.accounts.github import GitHubAuthenticationManager, GitHubCLIManager
from src.openclone.accounts.openai_api import OpenAIProvider
from src.openclone.accounts.registry import ProviderAuthState, UnifiedProviderRegistry
from src.openclone.accounts.security import CredentialSecurityManager, redact_secrets


def _make_fake_jwt(claims: Dict[str, Any]) -> str:
    hdr = base64.urlsafe_b64encode(json.dumps({"alg": "RS256", "typ": "JWT"}).encode()).decode().rstrip("=")
    pld = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
    sig = base64.urlsafe_b64encode(b"fakesig").decode().rstrip("=")
    return f"{hdr}.{pld}.{sig}"


def _cp(rc: int = 0, stdout: str = "", stderr: str = "") -> subprocess.CompletedProcess:
    return subprocess.CompletedProcess(args=["gh"], returncode=rc, stdout=stdout, stderr=stderr)


# ---------------------------------------------------------------------------
# 1-5: GitHub CLI Authentication & Repository Access
# ---------------------------------------------------------------------------


def test_github_cli_missing_and_auth_flows(tmp_path: Path, monkeypatch):
    reg = UnifiedProviderRegistry(state_file=tmp_path / "providers.json")

    # 1. Missing gh CLI
    missing_cli = GitHubCLIManager(which_fn=lambda _: None)
    gh_missing = GitHubAuthenticationManager(cli=missing_cli, registry=reg)
    res_missing = gh_missing.connect()
    assert res_missing["ok"] is False
    assert res_missing["state"] == ProviderAuthState.NOT_INSTALLED.value
    assert "winget install" in "\n".join(res_missing["instructions"])

    # 2. Successful auth + setup-git + api user
    def ok_runner(cmd: List[str], interactive: bool) -> subprocess.CompletedProcess:
        if cmd[1:3] == ["auth", "login"]:
            return _cp(0, "Logged in")
        if cmd[1:3] == ["auth", "setup-git"]:
            return _cp(0, "")
        if cmd[1:3] == ["auth", "status"]:
            return _cp(0, "Logged in to github.com account octocat\nGit operations protocol: https\nToken scopes: 'repo', 'read:org'")
        if cmd[1:3] == ["api", "user"]:
            return _cp(0, json.dumps({"login": "octocat", "name": "Octo Cat", "html_url": "https://github.com/octocat"}))
        if cmd[1:3] == ["auth", "logout"]:
            return _cp(0, "Logged out")
        return _cp(0, "")

    cli_ok = GitHubCLIManager(which_fn=lambda _: "gh", runner=ok_runner)
    gh_ok = GitHubAuthenticationManager(
        cli=cli_ok,
        registry=reg,
        git_runner=lambda _: _cp(0, "!gh auth git-credential\n"),
    )
    res_ok = gh_ok.connect(protocol="https")
    assert res_ok["ok"] is True
    assert res_ok["status"]["state"] == ProviderAuthState.CONNECTED.value
    assert res_ok["status"]["username"] == "octocat"
    assert res_ok["status"]["git_configured"] is True

    # Multi-account GitHub list & switch
    cli_multi = GitHubCLIManager(
        which_fn=lambda _: "gh",
        runner=lambda cmd, _: (
            _cp(0, "github.com\n  ✓ Logged in to github.com account user_one (keyring)\n  - Active account: true\n  - Git operations protocol: https\n  ✓ Logged in to github.com account user_two (keyring)\n  - Active account: false\n  - Git operations protocol: ssh")
            if cmd[1:3] == ["auth", "status"]
            else (_cp(0, json.dumps({"login": "user_two"})) if cmd[1:3] == ["api", "user"] else _cp(0, ""))
        ),
    )
    gh_multi = GitHubAuthenticationManager(cli=cli_multi, registry=reg)
    accts = gh_multi.list_accounts()
    assert accts["ok"] is True
    assert len(accts["accounts"]) == 2
    sw = gh_multi.switch_account("user_two")
    assert sw["ok"] is True
    assert sw["active_account"] == "user_two"

    # 19. Disconnect
    disc = gh_ok.disconnect()
    assert disc["state"] == ProviderAuthState.DISCONNECTED.value

    # 3. Cancelled auth
    cli_cancel = GitHubCLIManager(
        which_fn=lambda _: "gh",
        runner=lambda cmd, _: _cp(1, "", "cancelled by user") if cmd[1:3] == ["auth", "login"] else _cp(1, "", ""),
    )
    res_cancel = GitHubAuthenticationManager(cli=cli_cancel, registry=reg).connect()
    assert res_cancel["ok"] is False
    assert res_cancel["state"] == ProviderAuthState.FAILED.value

    # 4. Expired auth
    cli_exp = GitHubCLIManager(
        which_fn=lambda _: "gh",
        runner=lambda cmd, _: _cp(1, "", "token expired, please re-authenticate"),
    )
    st_exp = GitHubAuthenticationManager(cli=cli_exp, registry=reg).status()
    assert st_exp.state == ProviderAuthState.EXPIRED

    # 5. Repository access denied + auto repo creation with details
    cli_denied = GitHubCLIManager(
        which_fn=lambda _: "gh",
        runner=lambda cmd, _: _cp(1, "", "HTTP 403: Resource not accessible by integration"),
    )
    repo_res = GitHubAuthenticationManager(cli=cli_denied, registry=reg).repos.inspect_repo("private/repo")
    assert repo_res["ok"] is False
    assert repo_res["state"] == ProviderAuthState.NOT_AUTHORIZED.value

    seen_cmds: List[List[str]] = []
    cli_create = GitHubCLIManager(
        which_fn=lambda _: "gh",
        runner=lambda cmd, _: seen_cmds.append(cmd) or _cp(0, "https://github.com/octocat/demo-app"),
    )
    (tmp_path / "pyproject.toml").write_text('[project]\nname = "demo-app"\ndescription = "Demo app"\n', encoding="utf-8")
    created = GitHubAuthenticationManager(cli=cli_create, registry=reg).repos.create_repo(
        auto=True,
        visibility="public",
        push=True,
        workspace_root=tmp_path,
    )
    assert created["ok"] is True
    assert created["visibility"] == "public"
    assert created["description"] == "Demo app"
    assert any("--push" in c and "--description" in c for c in seen_cmds)

    # Interactive `github repo create` asks Name, Description (mentions empty), and Approval
    answers_cancel = iter(["my-new-repo", "", "private", "n"])
    monkeypatch.setattr("builtins.input", lambda _p: next(answers_cancel))
    rc_cancel = handle_github_command(["repo", "create"], gh_auth=GitHubAuthenticationManager(cli=cli_create, registry=reg), as_json=False)
    assert rc_cancel == 0
    assert len(seen_cmds) == 1  # not created when cancelled

    answers_ok = iter(["my-new-repo", "", "public", "y"])
    monkeypatch.setattr("builtins.input", lambda _p: next(answers_ok))
    rc_ok = handle_github_command(["repo", "create"], gh_auth=GitHubAuthenticationManager(cli=cli_create, registry=reg), as_json=False)
    assert rc_ok == 0
    assert len(seen_cmds) == 2


# ---------------------------------------------------------------------------
# 6-8: Chrome Browser Manager & URL Validation
# ---------------------------------------------------------------------------


def test_chrome_browser_manager_available_unavailable_and_allowlist():
    validator = BrowserURLValidator()
    assert validator.validate("https://chatgpt.com")[0] is True
    assert validator.validate("http://chatgpt.com")[0] is False
    assert validator.validate("https://evil.example.com")[0] is False

    # 6. Chrome available via registry
    launched: List[str] = []
    det_ok = ChromeDetector(
        platform_name="win32",
        registry_lookup=lambda: r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        path_exists=lambda p: "chrome.exe" in p,
    )
    bm_ok = BrowserManager(
        BrowserLauncher(
            detector=det_ok,
            chrome_runner=lambda path, url: launched.append(f"{path}::{url}") or True,
        )
    )
    assert bm_ok.status()["chrome_available"] is True
    open_res = bm_ok.open_target("chatgpt")
    assert open_res["ok"] is True
    assert open_res["browser"] == "chrome"
    assert launched and "https://chatgpt.com" in launched[0]

    # 7. Chrome unavailable -> graceful system fallback
    sys_opened: List[str] = []
    det_none = ChromeDetector(
        platform_name="win32",
        registry_lookup=lambda: None,
        path_exists=lambda _: False,
        which_fn=lambda _: None,
    )
    bm_fb = BrowserManager(
        BrowserLauncher(
            detector=det_none,
            system_opener=lambda url: sys_opened.append(url) or True,
        )
    )
    assert bm_fb.status()["chrome_available"] is False
    fb_res = bm_fb.open_target("github")
    assert fb_res["ok"] is True
    assert fb_res["browser"] == "system-default"
    assert sys_opened == ["https://github.com"]


# ---------------------------------------------------------------------------
# 9-14 & 19: Sign in with ChatGPT (OAuth + PKCE + Plan Usage + Refresh)
# ---------------------------------------------------------------------------


def test_chatgpt_sign_in_plan_usage_limits_refresh_and_security(tmp_path: Path):
    class FakeKeyring:
        def __init__(self) -> None:
            self.data: Dict[str, str] = {}

        def set_password(self, service: str, key: str, value: str) -> None:
            self.data[f"{service}:{key}"] = value

        def get_password(self, service: str, key: str) -> str:
            return self.data.get(f"{service}:{key}", "")

        def delete_password(self, service: str, key: str) -> None:
            self.data.pop(f"{service}:{key}", None)

    kr = FakeKeyring()
    sec = CredentialSecurityManager(keyring_backend=kr, state_dir=tmp_path, enable_dpapi=False)
    reg = UnifiedProviderRegistry(state_file=tmp_path / "providers.json")

    det_none = ChromeDetector(platform_name="linux", path_exists=lambda _: False, which_fn=lambda _: None)
    bm = BrowserManager(BrowserLauncher(detector=det_none, system_opener=lambda _: True))

    # Build a manager that captures the generated state/nonce for simulated OAuth callbacks
    captured: Dict[str, Any] = {}

    def form_ok(url: str, form: Dict[str, str], timeout: float) -> Dict[str, Any]:
        if form.get("grant_type") == "refresh_token":
            return {"status_code": 200, "body": json.dumps({"access_token": "at_refreshed_123", "expires_in": 3600})}
        id_tok = _make_fake_jwt(
            {
                "iss": "https://auth.openai.com",
                "aud": "client_test_123",
                "exp": time.time() + 3600,
                "nonce": captured["nonce"],
                "sub": "user_abc",
                "email": "dev@example.com",
            }
        )
        return {
            "status_code": 200,
            "body": json.dumps(
                {
                    "access_token": "at_initial_123",
                    "refresh_token": "rt_initial_123",
                    "id_token": id_tok,
                    "scope": captured.get("granted_scope", "openid profile email"),
                    "expires_in": 3600,
                }
            ),
        }

    # 10. Authorization denied
    mgr = ChatGPTAuthManager(
        client_id="client_test_123",
        security=sec,
        browser=bm,
        registry=reg,
        form_transport=form_ok,
        state_dir=tmp_path,
    )
    denied = mgr.connect(callback_override=LoopbackResult(error="access_denied", error_description="User cancelled"))
    assert denied["ok"] is False
    assert denied["state"] == ProviderAuthState.NOT_AUTHORIZED.value

    # 9 & 11. Identity approved WITHOUT plan usage -> test_inference must return NOT_AUTHORIZED
    req = mgr.build_authorization_request(redirect_uri="http://127.0.0.1:9999/callback", request_plan_usage=False)
    captured["nonce"] = req["nonce"]
    captured["granted_scope"] = "openid profile email"
    ex_id = mgr.exchange_and_verify(
        code="authcode_1",
        returned_state=req["state"],
        expected_state=req["state"],
        expected_nonce=req["nonce"],
        code_verifier=req["code_verifier"],
        redirect_uri=req["redirect_uri"],
    )
    assert ex_id["ok"] is True
    assert ex_id["plan_usage_granted"] is False
    no_plan = mgr.test_inference("hello")
    assert no_plan["ok"] is False
    assert no_plan["state"] == ProviderAuthState.NOT_AUTHORIZED.value

    # 12. Plan usage granted + HTTP 429 usage limit reached
    req2 = mgr.build_authorization_request(redirect_uri="http://127.0.0.1:9999/callback", request_plan_usage=True)
    captured["nonce"] = req2["nonce"]
    captured["granted_scope"] = "openid profile email offline_access resource.invoke chatgpt.tokens.use.direct"
    ex_plan = mgr.exchange_and_verify(
        code="authcode_2",
        returned_state=req2["state"],
        expected_state=req2["state"],
        expected_nonce=req2["nonce"],
        code_verifier=req2["code_verifier"],
        redirect_uri=req2["redirect_uri"],
    )
    assert ex_plan["ok"] is True
    assert ex_plan["plan_usage_granted"] is True

    mgr._json_transport = lambda m, u, h, b, t: {"status_code": 429, "error": "HTTP 429"}
    lim = mgr.test_inference("hello")
    assert lim["ok"] is False
    assert lim.get("rate_limited") is True
    assert mgr.get_usage()["limit_hits"] == 1

    # 13. Token refresh
    ref = mgr.refresh_tokens()
    assert ref["ok"] is True

    # 14. Secure credential storage: providers_state.json must NOT contain raw tokens
    raw_state = (tmp_path / "providers.json").read_text(encoding="utf-8")
    assert "at_initial_123" not in raw_state
    assert "at_refreshed_123" not in raw_state
    assert "rt_initial_123" not in raw_state
    assert "sk-secret1234567890" not in redact_secrets("error sk-secret1234567890")

    # 19. Disconnect
    disc = mgr.disconnect()
    assert disc["state"] == ProviderAuthState.DISCONNECTED.value


# ---------------------------------------------------------------------------
# 15-18 & 20: OpenAI API Provider, Streaming, Errors, CLI & Shell Compatibility
# ---------------------------------------------------------------------------


def test_openai_api_provider_errors_streaming_and_cli(capsys, tmp_path: Path, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    sec = CredentialSecurityManager(keyring_backend=None, state_dir=tmp_path, enable_dpapi=False)
    reg = UnifiedProviderRegistry(state_file=tmp_path / "providers.json")

    # 15. Valid API key + models + test + streaming
    def ok_transport(method: str, url: str, headers: Dict[str, str], body: Any, timeout: float) -> Dict[str, Any]:
        if url.endswith("/models"):
            return {"status_code": 200, "body": json.dumps({"data": [{"id": "gpt-4.1-mini"}, {"id": "gpt-4.1"}]})}
        return {"status_code": 200, "body": json.dumps({"output_text": "OK", "usage": {"input_tokens": 5, "output_tokens": 1, "total_tokens": 6}})}

    prov = OpenAIProvider(security=sec, registry=reg, transport=ok_transport)
    assert prov.connect("sk-valid-test-key-123456")["ok"] is True
    assert "gpt-4.1-mini" in prov.list_models()["models"]
    assert prov.test("Reply OK")["ok"] is True

    prov.requests._stream_transport = lambda u, h, b, t: iter(
        [
            'data: {"type": "response.output_text.delta", "delta": "Hel"}',
            'data: {"type": "response.output_text.delta", "delta": "lo"}',
            "data: [DONE]",
        ]
    )
    chunks = list(prov.requests.stream_respond("sk-valid-test-key-123456", "hi"))
    assert "".join(chunks) == "Hello"

    # 16. Invalid API key
    prov_401 = OpenAIProvider(
        security=sec,
        registry=reg,
        transport=lambda m, u, h, b, t: {"status_code": 401, "error": "HTTP 401 Unauthorized"},
    )
    res_401 = prov_401.connect("sk-invalid-key-123456")
    assert res_401["ok"] is False
    assert res_401["state"] == ProviderAuthState.NOT_AUTHORIZED.value

    # 17. Rate limiting
    prov_429 = OpenAIProvider(
        security=sec,
        registry=reg,
        transport=lambda m, u, h, b, t: {"status_code": 429, "error": "HTTP 429"},
    )
    res_429 = prov_429.test("hi")
    assert res_429["ok"] is False
    assert res_429["state"] == "RATE_LIMITED"

    # 18. Network failure
    prov_net = OpenAIProvider(
        security=sec,
        registry=reg,
        transport=lambda m, u, h, b, t: {"status_code": 0, "error": "Connection refused"},
    )
    res_net = prov_net.connect("sk-valid-test-key-123456")
    assert res_net["ok"] is False
    assert res_net["state"] == ProviderAuthState.FAILED.value

    # 19. Disconnect
    assert prov.disconnect()["state"] == ProviderAuthState.DISCONNECTED.value

    # 20. Command handler compatibility
    monkeypatch.setenv("OPENCLONE_STATE_DIR", str(tmp_path))
    assert handle_browser_command(["status"], as_json=True) == 0
    assert handle_chatgpt_command(["status"], as_json=True) == 0
    assert handle_openai_command(["status"], openai_provider=prov, as_json=True) in (0, 1)
    assert handle_github_command(["status"], as_json=True) in (0, 1)


def test_vercel_account_connect_deploy_and_disconnect(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("OPENCLONE_STATE_DIR", str(tmp_path))
    monkeypatch.delenv("VERCEL_TOKEN", raising=False)

    from src.openclone.accounts.commands import handle_vercel_command
    from src.openclone.accounts.vercel import VercelAccountManager, VercelCLIManager

    sec = CredentialSecurityManager(keyring_backend=None, state_dir=tmp_path, enable_dpapi=False)
    reg = UnifiedProviderRegistry(state_file=tmp_path / "providers.json")

    def http_ok(method: str, url: str, headers: Dict[str, str], timeout: float) -> Dict[str, Any]:
        if url.endswith("/v2/user"):
            return {"status_code": 200, "body": json.dumps({"user": {"username": "vercel_dev"}})}
        if url.endswith("/v9/projects"):
            return {"status_code": 200, "body": json.dumps({"projects": [{"name": "openclone-web", "framework": "nextjs"}]})}
        return {"status_code": 404, "error": "Not found"}

    seen_cmds: List[List[str]] = []
    cli = VercelCLIManager(
        which_fn=lambda _: "vercel",
        runner=lambda cmd, interactive, cwd: seen_cmds.append(cmd) or _cp(0, "https://openclone-web.vercel.app\n"),
    )
    mgr = VercelAccountManager(cli=cli, security=sec, registry=reg, http=http_ok, state_dir=tmp_path)

    # Connect with token
    conn = mgr.connect(token="vcel_test_token_123456")
    assert conn["ok"] is True and conn["username"] == "vercel_dev"
    assert mgr.list_projects()["projects"][0]["name"] == "openclone-web"

    # Preview deploy succeeds automatically
    prev = mgr.deploy(tmp_path, target="preview")
    assert prev["ok"] is True and prev["url"] == "https://openclone-web.vercel.app"

    # Production deploy blocked without approval
    blocked = mgr.deploy(tmp_path, target="production", approved=False)
    assert blocked["ok"] is False and blocked["blocked"] is True

    # Production deploy succeeds with approval
    prod = mgr.deploy(tmp_path, target="production", approved=True)
    assert prod["ok"] is True and "--prod" in seen_cmds[-1]

    # CLI handler + disconnect
    assert handle_vercel_command(["status"], vercel=mgr, workspace=tmp_path, as_json=True) == 0
    assert mgr.disconnect()["state"] == ProviderAuthState.DISCONNECTED.value
