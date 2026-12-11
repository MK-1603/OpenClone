#!/usr/bin/env python3
"""Run OpenClone 3.0 deterministic comparative benchmark and write AUDIT/BENCHMARK_REPORT.md."""
from __future__ import annotations

import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.quality.benchmark import run_deterministic_benchmark


def main() -> int:
    res = run_deterministic_benchmark(REPO_ROOT)
    rows = "\n".join(
        f"| {t['mode']} | {t['initial_score']} -> {t['final_score']} | `{t['passed_quality_gate']}` | `{t['repair_success']}` | `{t['security_controls_enforced']}` | {t['duration_ms']} ms |"
        for t in res["tracks"]
    )
    md = (
        "# OpenClone 3.0 Comparative Benchmark Report (`AUDIT/BENCHMARK_REPORT.md`)\n\n"
        f"- **Scope:** {res['benchmark_scope']}\n"
        f"- **Total Duration:** {res['total_duration_ms']} ms\n\n"
        "| Mode | Score (Before -> After) | Quality Gate | Auto-Repair | Security Controls | Duration |\n"
        "|---|---|---|---|---|---|\n"
        f"{rows}\n"
    )
    out = REPO_ROOT / "AUDIT" / "BENCHMARK_REPORT.md"
    out.write_text(md, encoding="utf-8", newline="\n")
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
