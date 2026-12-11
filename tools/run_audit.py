#!/usr/bin/env python3
"""Unified CLI wrapper for OpenClone UI/UX Evidence Runner (tools/run_audit.py)."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
_RUNNER_PATH = REPO_ROOT / "skills" / "uiux-audit" / "scripts" / "run_audit.py"
_spec = importlib.util.spec_from_file_location("openclone_run_audit", _RUNNER_PATH)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)

run_audit = _mod.run_audit
run_repair_cycle = _mod.run_repair_cycle
apply_suppressions = _mod.apply_suppressions
update_trend_report = _mod.update_trend_report
run_lighthouse_median_of_3 = _mod.run_lighthouse_median_of_3
render_markdown_report = _mod.render_markdown_report
_load_banned_wrong_fixes = _mod._load_banned_wrong_fixes
probe_runtime_capabilities = _mod.probe_runtime_capabilities
main = _mod.main

if __name__ == "__main__":
    raise SystemExit(main())
