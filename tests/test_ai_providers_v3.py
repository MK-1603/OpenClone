"""Tests for OpenClone AI Provider Integration, Credentials, Browser Launcher, Compare, and Research."""
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.ai import (
    AIProviderManager,
    AIProviderState,
    BrowserLauncher,
    MultiModelResearchOrchestrator,
    WebResearchTool,
    mask_secret,
)
from src.openclone.ai.adapters import QwenAdapter


def _mock_transport(method: str, url: str, headers: dict, body: dict | None, timeout: float):
    if "openai.com" in url:
        if method == "GET":
            return {"status_code": 200, "body": json.dumps({"data": [{"id": "gpt-4.1-mini"}]})}
        return {"status_code": 200, "body": json.dumps({"output_text": "OpenAI OK", "usage": {"input_tokens": 5, "output_tokens": 3}})}
    if "anthropic.com" in url:
        if "bad" in headers.get("x-api-key", ""):
            return {"status_code": 401, "error": "HTTP 401"}
        if method == "GET":
            return {"status_code": 200, "body": json.dumps({"data": [{"id": "claude-3-5-sonnet-latest"}]})}
        return {"status_code": 200, "body": json.dumps({"content": [{"text": "Claude OK"}], "usage": {"input_tokens": 4, "output_tokens": 2}})}
    if "googleapis.com" in url:
        if method == "GET":
            return {"status_code": 200, "body": json.dumps({"models": [{"name": "models/gemini-2.5-flash"}]})}
        return {"status_code": 200, "body": json.dumps({"candidates": [{"content": {"parts": [{"text": "Gemini OK"}]}}], "usageMetadata": {"promptTokenCount": 3, "candidatesTokenCount": 2}})}
    if "moonshot.ai" in url:
        if method == "GET":
            return {"status_code": 429, "error": "HTTP 429"}
        return {"status_code": 429, "error": "HTTP 429"}
    if "dashscope" in url:
        if method == "GET":
            return {"status_code": 200, "body": json.dumps({"data": [{"id": "qwen-plus"}]})}
        return {"status_code": 200, "body": json.dumps({"choices": [{"message": {"content": "Qwen OK"}}], "usage": {"prompt_tokens": 6, "completion_tokens": 4}})}
    return {"status_code": 0, "error": "Timeout"}


def test_all_five_adapters_credentials_health_compare_and_research(monkeypatch, tmp_path: Path):
    for var in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY", "KIMI_API_KEY", "DASHSCOPE_API_KEY"):
        monkeypatch.delenv(var, raising=False)

    assert mask_secret("example-placeholder-123456") == "exam...3456"
    mgr = AIProviderManager(workspace_root=tmp_path, transport=_mock_transport)

    # Missing keys -> NOT_CONFIGURED
    st_empty = {s["provider"]: s["status"] for s in mgr.list_status(probe=False)}
    assert all(v == AIProviderState.NOT_CONFIGURED.value for v in st_empty.values())

    # Set session credentials & verify never written to ai_config.json
    mgr.credentials.set_key("openai", "test-openai-val-001")
    mgr.credentials.set_key("claude", "bad-claude-val-001")
    mgr.credentials.set_key("gemini", "test-gemini-val-001")
    mgr.credentials.set_key("kimi", "test-kimi-val-001")
    mgr.credentials.set_key("qwen", "test-qwen-val-001")

    mgr.set_default_provider("gemini")
    cfg_text = (tmp_path / ".openclone" / "ai_config.json").read_text(encoding="utf-8")
    assert "test-openai-val-001" not in cfg_text

    # Connectivity probes
    probed = {s["provider"]: s["status"] for s in mgr.list_status(probe=True)}
    assert probed["openai"] == AIProviderState.HEALTHY.value
    assert probed["claude"] == AIProviderState.AUTH_FAILED.value
    assert probed["gemini"] == AIProviderState.HEALTHY.value
    assert probed["kimi"] == AIProviderState.RATE_LIMITED.value
    assert probed["qwen"] == AIProviderState.HEALTHY.value

    # Model discovery & Qwen region endpoints
    assert "gpt-4.1-mini" in mgr.discovery.discover("openai")["models"]
    qwen_cn = QwenAdapter(region="cn")
    assert "dashscope.aliyuncs.com" in qwen_cn.base_url

    # Direct execution & usage tracking
    res = mgr.execution.ask("Explain OpenClone", provider="openai")
    assert res.ok is True
    assert res.text == "OpenAI OK"
    assert res.total_tokens == 8

    # Parallel multi-model comparison with partial failure handling
    cmp_res = mgr.execution.compare("Compare architectures")
    assert cmp_res["total_providers"] == 5
    assert cmp_res["succeeded_count"] == 3
    assert cmp_res["failed_count"] == 2
    assert len(mgr.usage.summary()) >= 3
    assert len(mgr.history.list()) >= 5

    # Multi-model research with source citation preservation
    web_tool = WebResearchTool(
        fetcher=lambda _url, _t: json.dumps({"Heading": "OpenClone", "AbstractText": "Deterministic framework", "AbstractURL": "https://example.org/openclone"})
    )
    research_res = MultiModelResearchOrchestrator(mgr, web_tool=web_tool).research("OpenClone architecture")
    assert research_res["source_backed_claims"][0]["url"] == "https://example.org/openclone"
    assert len(research_res["model_generated_analysis"]) == 5


def test_browser_launcher():
    opened_urls = []
    launcher = BrowserLauncher(opener=lambda url: (opened_urls.append(url), True)[1])
    for name in ("chatgpt", "claude", "gemini", "kimi", "qwen", "ai"):
        r = launcher.open_target(name)
        assert r["ok"] is True
    assert len(opened_urls) == 6
    assert launcher.open_target("https://evil.example.com")["ok"] is False
