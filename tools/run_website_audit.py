#!/usr/bin/env python3
"""Global Website Quality Engineering CLI (tools/run_website_audit.py).

Runs full-website route discovery, shared chrome/scrollbar/responsive/a11y/browser
audits across Modes A (Audit Only), B (Audit & Recommend), C (Audit & Auto-Fix),
and D (Full Website Upgrade), and emits all 10 Markdown reports.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.uiux.website_quality import EXECUTION_MODES, run_website_audit


def main() -> int:
    parser = argparse.ArgumentParser(description="OpenClone Global Website Quality Engineering CLI")
    parser.add_argument("--target", required=True, help="Website root directory")
    parser.add_argument("--mode", default="A", choices=list(EXECUTION_MODES.keys()), help="Execution mode A|B|C|D")
    parser.add_argument("--threshold", type=float, default=90.0, help="Pass score threshold")
    parser.add_argument("--max-iterations", type=int, default=5, help="Max repair iterations for modes C/D")
    parser.add_argument("--out-dir", default=None, help="Optional directory to write all 10 Markdown reports")
    args = parser.parse_args()

    out_dir = Path(args.out_dir) if args.out_dir else None
    res = run_website_audit(
        target_dir=Path(args.target),
        mode=args.mode,
        threshold=args.threshold,
        max_iterations=args.max_iterations,
        out_dir=out_dir,
    )
    print(json.dumps({
        "target_dir": res["target_dir"],
        "mode": res["mode"],
        "overall_score": res["overall_score"],
        "passed": res["passed"],
        "routes_inspected": res["routes_inspected"],
        "routes_discovered": res["routes_discovered"],
        "priority_counts": res["priority_counts"],
        "duration_ms": res["duration_ms"],
        "reports_written": len(res.get("reports_written", [])),
        "browser_audit_status": res["browser_audit_status"],
    }, indent=2))
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
