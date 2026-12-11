"""Tests for OpenClone 3D, Motion & Interactive Web Engineering System."""
from __future__ import annotations

from pathlib import Path

from src.openclone.motion import (
    ANIMATION_PRESETS,
    DURATION_TOKENS,
    MotionEngineeringSystem,
    export_motion_css,
)
from src.openclone.uiux.auditors import run_audited_uiux_build_pipeline


def test_motion_tokens_and_17_presets():
    assert len(ANIMATION_PRESETS) == 17
    assert "Rotate3D" in ANIMATION_PRESETS
    assert "Reveal" in ANIMATION_PRESETS
    assert DURATION_TOKENS["snap"] == 150
    css = export_motion_css()
    assert "--motion-dur-smooth: 480ms;" in css
    assert "--motion-ease-spring:" in css


def test_3d_tech_selection_and_responsive_policies():
    card_rec = MotionEngineeringSystem.recommend_3d_technology("interactive 3d flip card")
    assert card_rec.use_webgl_engine is False

    r3f_rec = MotionEngineeringSystem.recommend_3d_technology("react 3d product configurator", mobile_target=True)
    assert r3f_rec.use_webgl_engine is True
    assert r3f_rec.lazy_load_required is True
    assert r3f_rec.polygon_budget <= 50_000

    policy = MotionEngineeringSystem.get_responsive_motion_policy()
    assert policy["desktop"]["pointer_3d_tilt"] is True
    assert policy["mobile"]["pointer_3d_tilt"] is False
    assert policy["mobile"]["scroll_hijacking_allowed"] is False


def test_scroll_filters_and_real_content_filtering():
    scroll_spec = MotionEngineeringSystem.get_scroll_engineering_spec()
    assert set(scroll_spec["direction_detection"]["states"]) == {"UP", "DOWN", "STOPPED", "STARTED"}

    items = [
        {"title": "ScoutX-4", "category": "aerial", "price": 3400},
        {"title": "RootNode", "category": "soil", "price": 290},
        {"title": "HydroValve", "category": "irrigation", "price": 680},
    ]
    res = MotionEngineeringSystem.filter_content_items(items, category="soil")
    assert res["total"] == 1 and res["items"][0]["title"] == "RootNode"

    empty = MotionEngineeringSystem.filter_content_items(items, query="nonexistent")
    assert empty["empty"] is True


def test_motion_qa_and_all_8_auditors_on_agri_3d_site():
    repo_root = Path(__file__).resolve().parents[1]
    css = (repo_root / "examples" / "agri-3d-site" / "styles.css").read_text(encoding="utf-8")
    html = (repo_root / "examples" / "agri-3d-site" / "index.html").read_text(encoding="utf-8")

    mqa = MotionEngineeringSystem.run_motion_qa(css, html)
    assert mqa["passed"] is True
    assert mqa["presets_available"] == 17

    ui_res = run_audited_uiux_build_pipeline("Build 3D agricultural site", css, html)
    assert ui_res["passed"] is True
