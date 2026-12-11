#!/usr/bin/env python3
"""CI Drift Checker (tools/check_adapters.py).

Fails with exit code 1 if any generated adapter file differs from a fresh build.
"""
from __future__ import annotations

from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.build_adapters import render_all_outputs


def check_adapters(root: Path = REPO_ROOT) -> list[str]:
    expected = render_all_outputs(root)
    drifted: list[str] = []
    for path, content in expected.items():
        if not path.exists():
            drifted.append(f"MISSING: {path.relative_to(root)}")
            continue
        actual = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        if actual != content.replace("\r\n", "\n"):
            drifted.append(f"DRIFTED: {path.relative_to(root)}")
    return drifted


def main() -> int:
    drifted = check_adapters(REPO_ROOT)
    if drifted:
        print("Adapter drift detected:")
        for d in drifted:
            print(" -", d)
        return 1
    print("PASS: All generated adapters match core/ and tokens/tokens.dtcg.json.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
