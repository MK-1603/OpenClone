#!/usr/bin/env python3
"""Validate catalog/errors.json against catalog/errors.schema.json (CI gate)."""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = REPO_ROOT / "catalog" / "errors.json"
SCHEMA_PATH = REPO_ROOT / "catalog" / "errors.schema.json"


def validate_catalog(catalog_path: Path = CATALOG_PATH, schema_path: Path = SCHEMA_PATH) -> list[str]:
    errors: list[str] = []
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    items = json.loads(catalog_path.read_text(encoding="utf-8"))
    if not isinstance(items, list) or not items:
        return ["Catalog must be a non-empty JSON array."]

    try:
        import jsonschema
        jsonschema.validate(instance=items, schema=schema)
    except ImportError:
        pass
    except Exception as exc:
        errors.append(f"JSON Schema validation failed: {exc}")

    req_keys = set(schema["items"]["required"])
    seen_ids: set[str] = set()
    for idx, item in enumerate(items):
        missing = req_keys - set(item.keys())
        if missing:
            errors.append(f"Item {idx}: missing keys {sorted(missing)}")
        eid = item.get("id", "")
        if eid in seen_ids:
            errors.append(f"Duplicate id: {eid}")
        seen_ids.add(eid)
        if not str(item.get("fix", "")).strip():
            errors.append(f"{eid}: missing fix")
        if not item.get("wrong_fixes"):
            errors.append(f"{eid}: missing wrong_fixes")
        sources = item.get("sources") or []
        if not sources:
            errors.append(f"{eid}: missing sources")
        for s in sources:
            if not re.match(r"^https?://", str(s.get("url", ""))):
                errors.append(f"{eid}: invalid source url {s.get('url')}")
    return errors


def main() -> int:
    errs = validate_catalog()
    if errs:
        print("Catalog validation FAILED:")
        for e in errs:
            print(" -", e)
        return 1
    items = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    print(f"PASS: catalog/errors.json validated ({len(items)} rules, 0 errors).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
