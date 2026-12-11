"""Tests for Central Resource Management, Worker Contracts, Templates, Doctor, and Install Subcommands."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))

from src.openclone.core.resources import (  # noqa: E402
    REQUIRED_CONTRACTS,
    REQUIRED_TEMPLATES,
    get_templates_dir,
    get_worker_contracts_dir,
    get_worker_registry_dir,
    load_worker_definitions,
    validate_bundled_resources,
)


def test_central_resources_and_worker_registry() -> None:
    cdir = get_worker_contracts_dir()
    wdir = get_worker_registry_dir()
    tdir = get_templates_dir()
    assert cdir is not None and all((cdir / c).is_file() for c in REQUIRED_CONTRACTS)
    assert wdir is not None
    assert tdir is not None and all((tdir / t).is_file() for t in REQUIRED_TEMPLATES)

    workers = load_worker_definitions()
    assert len(workers) >= 73

    summary = validate_bundled_resources()
    assert summary["ok"] is True
    assert summary["missing_contracts"] == []
    assert summary["missing_templates"] == []
