"""Tests for AnimationLifecycleManager and Anvil Public Matriculation School Demo."""
from __future__ import annotations

from pathlib import Path
import pytest

from src.openclone.motion import (
    AnimationLifecycleManager,
    AnimationState,
    MotionEngineeringSystem,
)
from src.openclone.uiux.auditors import run_audited_uiux_build_pipeline


def test_animation_lifecycle_state_machine():
    mgr = AnimationLifecycleManager()
    mgr.register("hero-reveal", "Reveal")
    mgr.transition("hero-reveal", AnimationState.TRIGGERED)
    mgr.transition("hero-reveal", AnimationState.RUNNING)

    with pytest.raises(RuntimeError):
        mgr.register("hero-reveal", "Reveal")

    mgr.transition("hero-reveal", AnimationState.COMPLETED)
    mgr.transition("hero-reveal", AnimationState.CLEANUP)
    info = mgr.get("hero-reveal")
    assert info["state"] == "CLEANUP"
    assert info["history"] == ["IDLE", "TRIGGERED", "RUNNING", "COMPLETED", "CLEANUP"]


def test_anvil_school_demo_passes_all_8_auditors_and_motion_qa():
    repo_root = Path(__file__).resolve().parents[1]
    anvil_dir = repo_root / "examples" / "anvil-school"
    css = (anvil_dir / "styles.css").read_text(encoding="utf-8")
    html = (anvil_dir / "index.html").read_text(encoding="utf-8")

    # Verify required school profile & 6 CBSE levels
    for level in ("Pre-KG", "Kindergarten", "Primary School", "Middle School", "Secondary School", "Higher Secondary School"):
        assert level in html, f"Missing academic level {level}"
    assert "Anvil Public Matriculation School" in html
    assert "CBSE" in html
    assert (anvil_dir / "parent-portal.html").exists()

    mqa = MotionEngineeringSystem.run_motion_qa(css, html)
    assert mqa["passed"] is True, mqa["issues"]

    ui_res = run_audited_uiux_build_pipeline("Build Anvil Public Matriculation School CBSE website", css, html)
    assert ui_res["passed"] is True, [a for a in ui_res["auditors"] if not a["passed"]]
