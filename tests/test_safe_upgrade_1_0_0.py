"""Safe Upgrade 1.0.0 Verification: ChatGPT Credential Preservation, Help System & Providers."""
from __future__ import annotations

import sys
from pathlib import Path
from unittest import mock

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))

from src.openclone.accounts.chatgpt import ChatGPTAuthManager, LoopbackResult  # noqa: E402
from src.openclone.accounts.registry import ProviderAuthState  # noqa: E402
from src.openclone.ai.adapters import (  # noqa: E402
    AnthropicAdapter,
    GeminiAdapter,
    KimiAdapter,
    OpenAIAdapter,
    QwenAdapter,
)


def test_chatgpt_browser_launch_failure_returns_immediately(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENCLONE_CONFIG_DIR", str(tmp_path / "cfg"))
    monkeypatch.setenv("OPENCLONE_DATA_DIR", str(tmp_path / "data"))
    fake_browser = mock.MagicMock()
    fake_browser.open_auth_url.return_value = {"ok": False, "error": "Browser unavailable"}
    mgr = ChatGPTAuthManager(state_dir=tmp_path / "state", browser=fake_browser)
    res = mgr.connect(timeout=60.0)
    assert res["ok"] is False
    assert res["browser_opened"] is False
    assert "Browser unavailable" in res["error"]


def test_chatgpt_failed_reconnect_preserves_existing_session(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENCLONE_CONFIG_DIR", str(tmp_path / "cfg"))
    monkeypatch.setenv("OPENCLONE_DATA_DIR", str(tmp_path / "data"))
    fake_browser = mock.MagicMock()
    fake_browser.open_auth_url.return_value = {"ok": True}
    mgr = ChatGPTAuthManager(state_dir=tmp_path / "state", browser=fake_browser)
    mgr._accounts_meta["active_account"] = "user@example.com"
    mgr.security.set_json_secret(
        mgr.CREDENTIAL_NAMESPACE,
        mgr._cred_key_for("user@example.com"),
        {"account_id": "user@example.com", "account_email": "user@example.com", "scopes": ["openid"], "plan_usage_granted": False},
    )
    res = mgr.connect(callback_override=LoopbackResult(error="invalid_client", error_description="invalid_client"))
    assert res["ok"] is False
    st = mgr.registry.get("chatgpt")
    assert st.state == ProviderAuthState.CONNECTED
    assert st.account_label == "user@example.com"


def test_all_ai_provider_adapters_present() -> None:
    ids = {
        OpenAIAdapter.provider_id,
        AnthropicAdapter.provider_id,
        GeminiAdapter.provider_id,
        KimiAdapter.provider_id,
        QwenAdapter.provider_id,
    }
    assert ids == {"openai", "claude", "gemini", "kimi", "qwen"}
