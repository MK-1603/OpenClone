"""Tests for OpenClone 3.0 deterministic comparative benchmark and runtime capability probes."""
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.quality.benchmark import run_deterministic_benchmark
from src.openclone.uiux.website_quality import probe_runtime_capabilities, run_website_audit


def test_deterministic_comparative_benchmark():
    res = run_deterministic_benchmark(REPO_ROOT)
    assert len(res["tracks"]) == 3
    baseline, uncoord, governed = res["tracks"]
    assert baseline["passed_quality_gate"] is False
    assert uncoord["passed_quality_gate"] is False
    assert governed["passed_quality_gate"] is True
    assert governed["repair_success"] is True
    assert governed["security_controls_enforced"] is True
    assert governed["final_score"] >= 90.0


def test_runtime_capability_probes_in_website_audit():
    probes = probe_runtime_capabilities()
    assert "playwright_installed" in probes
    assert "lighthouse_installed" in probes
    res = run_website_audit(REPO_ROOT / "examples" / "anvil-school", mode="A")
    assert "runtime_probes" in res
    assert res["duration_ms"] >= 0.0
    assert res["overall_score"] == 100.0
