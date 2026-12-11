"""Tests for Multi-Provider AI Integration (ChatGPT Dynamic Reg + Multi-Account, Claude CLI/API, Routing)."""
from __future__ import annotations

import base64
import json
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List

from src.openclone.accounts.browser import BrowserLauncher, BrowserManager, MultiBrowserDetector
from src.openclone.accounts.chatgpt import ChatGPTAuthManager, DYNAMIC_AGENT_CLIENT_ID
from src.openclone.accounts.claude import ClaudeCLIManager, ClaudeProvider
from src.openclone.accounts.commands import handle_chatgpt_command, handle_claude_command, handle_provider_command
from src.openclone.accounts.provider_router import UnifiedProviderRouter
from src.openclone.accounts.registry import ProviderAuthState, UnifiedProviderRegistry
from src.openclone.accounts.security import CredentialSecurityManager


def _make_jwt(claims: Dict[str, Any]) -> str:
    hdr = base64.urlsafe_b64encode(json.dumps({"alg": "RS256", "typ": "JWT"}).encode()).decode().rstrip("=")
    pld = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
    sig = base64.urlsafe_b64encode(b"sig").decode().rstrip("=")
    return f"{hdr}.{pld}.{sig}"


def _cp(rc: int = 0, stdout: str = "", stderr: str = "") -> subprocess.CompletedProcess:
    return subprocess.CompletedProcess(args=["claude"], returncode=rc, stdout=stdout, stderr=stderr)


def test_chatgpt_dynamic_registration_multi_account_and_models(tmp_path: Path, monkeypatch):
    monkeypatch.delenv("OPENCLONE_CHATGPT_CLIENT_ID", raising=False)
    sec = CredentialSecurityManager(keyring_backend=None, state_dir=tmp_path, enable_dpapi=False)
    reg = UnifiedProviderRegistry(state_file=tmp_path / "providers.json")
    det = MultiBrowserDetector(platform_name="linux", path_exists=lambda _: False, which_fn=lambda _: None)
    bm = BrowserManager(BrowserLauncher(detector=det, system_opener=lambda _: True))

    state_box: Dict[str, Any] = {}

    def form_transport(url: str, form: Dict[str, str], timeout: float) -> Dict[str, Any]:
        sub = state_box["sub"]
        email = state_box["email"]
        issued_cid = state_box["issued_cid"]
        id_tok = _make_jwt(
            {
                "iss": "https://auth.openai.com",
                "aud": issued_cid,
                "exp": time.time() + 3600,
                "nonce": state_box["nonce"],
                "sub": sub,
                "email": email,
            }
        )
        return {
            "status_code": 200,
            "body": json.dumps(
                {
                    "access_token": f"at_{sub}",
                    "refresh_token": f"rt_{sub}",
                    "id_token": id_tok,
                    "scope": state_box["scope"],
                    "expires_in": 3600,
                }
            ),
        }

    def json_transport(method: str, url: str, headers: Dict[str, str], body: Any, timeout: float) -> Dict[str, Any]:
        if url.endswith("/models"):
            return {"status_code": 200, "body": json.dumps({"data": [{"id": "gpt-4.1-mini"}, {"id": "o4-mini"}]})}
        return {"status_code": 200, "body": json.dumps({"output_text": "OK"})}

    mgr = ChatGPTAuthManager(
        security=sec,
        browser=bm,
        registry=reg,
        form_transport=form_transport,
        json_transport=json_transport,
        state_dir=tmp_path,
    )

    # Dynamic registration works without OPENCLONE_CHATGPT_CLIENT_ID
    req1 = mgr.build_authorization_request(redirect_uri="http://127.0.0.1:8123/callback", request_plan_usage=False)
    assert f"client_id={DYNAMIC_AGENT_CLIENT_ID}" in req1["url"]
    assert "ext_agent_host_id=urn%3Auuid%3A" in req1["url"]
    assert "agent_name_hint=OpenClone" in req1["url"]

    # Account 1: identity-only (no plan usage -> models blocked)
    state_box.update({"nonce": req1["nonce"], "sub": "u1", "email": "one@example.com", "issued_cid": "issued_cid_1", "scope": "openid profile email"})
    ex1 = mgr.exchange_and_verify(
        code="c1",
        returned_state=req1["state"],
        expected_state=req1["state"],
        expected_nonce=req1["nonce"],
        code_verifier=req1["code_verifier"],
        redirect_uri=req1["redirect_uri"],
        issued_client_id="issued_cid_1",
    )
    assert ex1["ok"] is True
    assert ex1["issued_client_id"] == "issued_cid_1"
    assert mgr.list_models()["ok"] is False

    # Account 2: with plan usage -> models discovered dynamically
    req2 = mgr.build_authorization_request(redirect_uri="http://127.0.0.1:8123/callback", request_plan_usage=True)
    state_box.update(
        {
            "nonce": req2["nonce"],
            "sub": "u2",
            "email": "two@example.com",
            "issued_cid": "issued_cid_2",
            "scope": "openid profile email offline_access resource.invoke chatgpt.tokens.use.direct",
        }
    )
    ex2 = mgr.exchange_and_verify(
        code="c2",
        returned_state=req2["state"],
        expected_state=req2["state"],
        expected_nonce=req2["nonce"],
        code_verifier=req2["code_verifier"],
        redirect_uri=req2["redirect_uri"],
        issued_client_id="issued_cid_2",
    )
    assert ex2["ok"] is True
    assert ex2["plan_usage_granted"] is True
    assert "gpt-4.1-mini" in mgr.list_models()["models"]

    # Multi-account listing & switching
    accts = mgr.list_accounts()
    assert len(accts) == 2
    assert mgr.switch_account("one@example.com")["ok"] is True
    assert mgr.status()["active_account"] == "one@example.com"
    assert mgr.client_id == "issued_cid_1"
    assert mgr.disconnect()["ok"] is True
    assert mgr.status()["active_account"] == "two@example.com"


def test_claude_cli_and_api_provider_and_routing(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("OPENCLONE_STATE_DIR", str(tmp_path))
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)

    sec = CredentialSecurityManager(keyring_backend=None, state_dir=tmp_path, enable_dpapi=False)
    reg = UnifiedProviderRegistry(state_file=tmp_path / "providers.json")

    # 1. Missing Claude CLI -> official install instructions
    cli_missing = ClaudeCLIManager(which_fn=lambda _: None, platform_name="win32")
    cl_missing = ClaudeProvider(cli=cli_missing, security=sec, registry=reg, state_dir=tmp_path)
    res_miss = cl_missing.connect()
    assert res_miss["ok"] is False
    assert res_miss["state"] == ProviderAuthState.NOT_INSTALLED.value
    assert "claude.ai/install.ps1" in "\n".join(res_miss["instructions"])

    # 2. Existing Claude CLI authenticated -> reused without re-login
    cli_authed = ClaudeCLIManager(
        which_fn=lambda _: "claude",
        runner=lambda cmd, _: _cp(0, json.dumps({"email": "dev@anthropic.example", "authMethod": "oauth"})) if cmd[1:3] == ["auth", "status"] else _cp(0, "2.1.0"),
    )
    cl_cli = ClaudeProvider(cli=cli_authed, security=sec, registry=reg, state_dir=tmp_path)
    res_cli = cl_cli.connect()
    assert res_cli["ok"] is True and res_cli["reused_existing"] is True

    # 3. Anthropic API key + models + generate + streaming + disconnect
    def anth_transport(method: str, url: str, headers: Dict[str, str], body: Any, timeout: float) -> Dict[str, Any]:
        if "bad" in headers.get("x-api-key", ""):
            return {"status_code": 401, "error": "HTTP 401"}
        if url.endswith("/models"):
            return {"status_code": 200, "body": json.dumps({"data": [{"id": "claude-3-5-sonnet-latest"}]})}
        return {"status_code": 200, "body": json.dumps({"content": [{"text": "Claude OK"}], "usage": {"input_tokens": 2, "output_tokens": 2}})}

    cl_api = ClaudeProvider(
        cli=cli_missing,
        security=sec,
        registry=reg,
        transport=anth_transport,
        state_dir=tmp_path,
        stream_transport=lambda u, h, b, t: iter(['data: {"type": "content_block_delta", "delta": {"text": "Hi"}}', "data: [DONE]"]),
    )
    assert cl_api.connect(api_key="sk-ant-bad-key-12345")["ok"] is False
    assert cl_api.connect(api_key="sk-ant-valid-key-12345", account_id="work")["ok"] is True
    assert cl_api.connect(api_key="sk-ant-valid-key-67890", account_id="personal")["ok"] is True
    assert len(cl_api.list_accounts()) == 2
    assert cl_api.switch_account("work")["active_account"] == "work"
    assert "claude-3-5-sonnet-latest" in cl_api.list_models()["models"]
    assert cl_api.test("hi")["ok"] is True
    assert "".join(cl_api.stream_respond("hi")) == "Hi"
    assert cl_api.configure(model="claude-3-7-sonnet-latest")["selected_model"] == "claude-3-7-sonnet-latest"
    assert cl_api.disconnect()["state"] == ProviderAuthState.DISCONNECTED.value

    # 4. Unified provider routing (`claude` is recognized!)
    router = UnifiedProviderRouter(state_dir=tmp_path)
    assert router.use_provider("claude")["active_provider"] == "claude"
    assert handle_provider_command(["list"], router=router, claude=cl_api, as_json=True) == 0
    assert handle_claude_command(["status"], claude_provider=cl_api, as_json=True) == 0
