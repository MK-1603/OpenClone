"""Tests for Universal Browser & Application Manager (apps, browser, open, custom registration)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import List

from src.openclone.accounts.apps import ApplicationRegistry, ApplicationState
from src.openclone.accounts.browser import BrowserLauncher, BrowserManager, MultiBrowserDetector
from src.openclone.accounts.commands import handle_apps_command, handle_browser_command, handle_open_command
from src.openclone.accounts.registry import UnifiedProviderRegistry


def _make_manager(tmp_path: Path, *, platform_name: str = "win32", installed: tuple[str, ...] = ("chrome", "edge", "firefox", "brave")):
    launched: List[str] = []
    exe_map = {
        "chrome.exe": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "msedge.exe": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        "firefox.exe": r"C:\Program Files\Mozilla Firefox\firefox.exe",
        "brave.exe": r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
    }
    id_by_exe = {"chrome.exe": "chrome", "msedge.exe": "edge", "firefox.exe": "firefox", "brave.exe": "brave"}

    def reg_lookup(exe: str):
        bid = id_by_exe.get(exe)
        return exe_map[exe] if bid in installed else None

    def path_exists(p: str) -> bool:
        for bid in installed:
            if bid in p.lower() or ("msedge" in p.lower() and bid == "edge"):
                return True
        return False

    def which_fn(b: str):
        for bid in installed:
            if bid in b or ("msedge" in b and bid == "edge"):
                return f"/usr/bin/{b}"
        return None

    det = MultiBrowserDetector(
        platform_name=platform_name,
        registry_lookup=reg_lookup,
        path_exists=path_exists,
        which_fn=which_fn,
    )
    launcher = BrowserLauncher(
        detector=det,
        chrome_runner=lambda exe, url, args=None: launched.append(f"{exe} {' '.join(args or [])} {url}") or True,
        system_opener=lambda url: launched.append(f"system::{url}") or True,
    )
    apps = ApplicationRegistry(config_path=tmp_path / "apps.json")
    prov = UnifiedProviderRegistry(state_file=tmp_path / "providers.json")
    mgr = BrowserManager(
        launcher=launcher,
        app_registry=apps,
        provider_registry=prov,
        config_path=tmp_path / "browser_config.json",
    )
    return mgr, launched


def test_existing_launches_json_consistency_and_browser_selection(tmp_path: Path):
    mgr, launched = _make_manager(tmp_path)

    # 1-3, 12. Existing ChatGPT, Claude, Gemini launches preserve JSON fields & truthful auth status
    for app_id, expected_url in (
        ("chatgpt", "https://chatgpt.com"),
        ("claude", "https://claude.ai"),
        ("gemini", "https://gemini.google.com"),
    ):
        res = mgr.open_target(app_id)
        assert res["ok"] is True
        assert res["application"] == app_id
        assert res["url"] == expected_url
        assert res["browser"] == "chrome"
        assert res["launch_status"] == ApplicationState.LAUNCHED.value
        assert res["integration_status"] == "NOT_CONNECTED"
        assert res["authentication_status"] != ApplicationState.AUTHENTICATED.value
        assert "note" in res

    # 5. Browser selection (--browser edge, firefox)
    r_edge = mgr.open_target("claude", browser="edge")
    assert r_edge["ok"] is True and r_edge["browser"] == "edge"
    r_ff = mgr.open_target("gemini", browser="firefox", profile="Work")
    assert r_ff["ok"] is True and r_ff["browser"] == "firefox"
    assert any("-P Work" in cmd for cmd in launched)


def test_cross_platform_detection_and_missing_browser_errors(tmp_path: Path):
    # 4, 13-15. Windows, Linux, macOS browser detection
    mgr_win, _ = _make_manager(tmp_path, platform_name="win32", installed=("chrome", "edge", "firefox", "brave"))
    assert all(b["available"] for b in mgr_win.list_browsers())

    mgr_lin, _ = _make_manager(tmp_path, platform_name="linux", installed=("firefox", "brave"))
    det_lin = {b["browser"]: b["available"] for b in mgr_lin.list_browsers()}
    assert det_lin["firefox"] is True and det_lin["brave"] is True and det_lin["chrome"] is False

    mgr_mac, _ = _make_manager(tmp_path, platform_name="darwin", installed=("chrome",))
    det_mac = {b["browser"]: b["available"] for b in mgr_mac.list_browsers()}
    assert det_mac["chrome"] is True and det_mac["edge"] is False

    # 6. Invalid application
    bad_app = mgr_win.open_target("nonexistent-app")
    assert bad_app["ok"] is False and bad_app["error_code"] == "UNKNOWN_APPLICATION"

    # 8. Missing browser when strict_browser=True (--browser edge when edge missing)
    mgr_no_edge, _ = _make_manager(tmp_path, platform_name="win32", installed=("chrome",))
    no_edge = mgr_no_edge.open_target("claude", browser="edge")
    assert no_edge["ok"] is False and no_edge["error_code"] == "BROWSER_NOT_INSTALLED"


def test_custom_app_registration_persistence_removal_and_invalid_url(tmp_path: Path, monkeypatch, capsys):
    monkeypatch.setenv("OPENCLONE_STATE_DIR", str(tmp_path))
    mgr, _ = _make_manager(tmp_path)

    # 7. Invalid URL rejected
    bad_url = mgr.apps.register_custom(app_id="my-app", display_name="My App", url="http://insecure.example.com")
    assert bad_url["ok"] is False and bad_url["error_code"] == "INVALID_URL"

    # Built-in cannot be overwritten or removed
    assert mgr.apps.register_custom(app_id="chatgpt", display_name="Fake", url="https://evil.example.com")["ok"] is False
    assert mgr.apps.remove_custom("chatgpt")["ok"] is False

    # 9, 11. Custom registration + config persistence across reload
    reg = mgr.apps.register_custom(
        app_id="linear-app",
        display_name="Linear",
        url="https://linear.app",
        category="pm",
        preferred_browser="edge",
    )
    assert reg["ok"] is True
    assert mgr.set_default("edge")["ok"] is True

    reloaded_apps = ApplicationRegistry(config_path=tmp_path / "apps.json")
    assert reloaded_apps.get("linear-app") is not None
    reloaded_mgr = BrowserManager(app_registry=reloaded_apps, config_path=tmp_path / "browser_config.json")
    assert reloaded_mgr.get_default() == "edge"

    # 10. Custom removal
    assert mgr.apps.remove_custom("linear-app")["ok"] is True
    assert ApplicationRegistry(config_path=tmp_path / "apps.json").get("linear-app") is None

    # Command handler smoke checks
    assert handle_browser_command(["list"], browser=mgr, as_json=True) == 0
    assert handle_apps_command(["status", "chatgpt"], browser=mgr, as_json=True) == 0
    assert handle_open_command(["chatgpt", "--browser", "chrome"], browser=mgr, as_json=True) == 0
