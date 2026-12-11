"""Unified UI/UX MCP tools (migrated from mcp/server.py into src/openclone/mcp)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional

from src.openclone.blueprint.models import LayoutType, PageDefinition
from src.openclone.blueprint.wireframes import WireframeEngine
from src.openclone.uiux.color_intelligence import ColorIntelligenceSystem
from src.openclone.uiux.website_quality import run_website_audit

REPO_ROOT = Path(__file__).resolve().parents[3]


def tool_audit_page(target: str, threshold: float = 90.0) -> Dict[str, Any]:
    """Run 25 specialized UI/UX auditors against an HTML/CSS target."""
    from tools.run_audit import run_audit

    return run_audit(Path(target), threshold=threshold)


def tool_audit_website(target: str, mode: str = "A", threshold: float = 90.0) -> Dict[str, Any]:
    """Run Global Website Quality Engineering audit across routes, chrome, and viewports."""
    return run_website_audit(Path(target), mode=mode, threshold=threshold)


def tool_check_contrast(fg_hex: str, bg_hex: str, min_ratio: float = 4.5) -> Dict[str, Any]:
    """Compute WCAG 2.2 contrast ratio and APCA Lc for a foreground/background hex pair."""
    wcag = ColorIntelligenceSystem.validate_pair("pair", fg_hex, bg_hex, min_ratio=min_ratio)
    apca_lc = ColorIntelligenceSystem.apca_contrast(fg_hex, bg_hex)
    return {
        "foreground": fg_hex,
        "background": bg_hex,
        "wcag_ratio": wcag.ratio,
        "passes_aa_normal": wcag.passes_aa_normal,
        "passes_aa_large": wcag.passes_aa_large,
        "passes_aaa_normal": wcag.passes_aaa_normal,
        "apca_lc": apca_lc,
        "issue": wcag.issue,
    }


def tool_generate_floorplan(title: str, layout: str = "landing") -> Dict[str, Any]:
    """Generate a 12/8/4-column responsive spatial floorplan and ASCII blueprint."""
    layout_map = {
        "landing": LayoutType.LANDING,
        "sidebar": LayoutType.SIDEBAR_WORKSPACE,
        "auth": LayoutType.AUTH_CARD,
    }
    page = PageDefinition(
        page_id=title.lower().replace(" ", "-"),
        title=title,
        route="/",
        layout=layout_map.get(layout.lower(), LayoutType.LANDING),
    )
    return WireframeEngine.generate_spatial_floorplan(page)


def tool_validate_tokens(
    tokens_path: str = "tokens/tokens.dtcg.json",
    repo_root: Path = REPO_ROOT,
) -> Dict[str, Any]:
    """Validate W3C DTCG tokens and theme contrast pairs (>= 4.5:1)."""
    p = Path(tokens_path)
    if not p.is_absolute():
        p = repo_root / p
    data = json.loads(p.read_text(encoding="utf-8"))
    themes = data.get("themes", {})
    failures = []
    for theme_name, vals in themes.items():
        bg = vals.get("bg-primary", {}).get("$value", "")
        fg = vals.get("text-primary", {}).get("$value", "")
        if bg and fg:
            res = ColorIntelligenceSystem.validate_pair(f"{theme_name}:body", fg, bg, min_ratio=4.5)
            if res.issue:
                failures.append(res.issue)
    return {
        "valid": len(failures) == 0,
        "themes_checked": list(themes.keys()),
        "failures": failures,
    }


def tool_list_findings(target: str, severity: Optional[str] = None) -> Dict[str, Any]:
    """List structured UI/UX findings for a target, optionally filtered by severity."""
    res = run_audit(Path(target))
    findings = res.get("findings", [])
    if severity:
        findings = [f for f in findings if f.get("severity") == severity.lower()]
    return {"target": target, "count": len(findings), "findings": findings}


UIUX_TOOLS: List[Dict[str, Any]] = [
    {
        "name": "audit_page",
        "description": "Run 25 specialized UI/UX auditors against an HTML/CSS target and return score + findings.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "Path to HTML/CSS file or directory to audit."},
                "threshold": {"type": "number", "default": 90.0, "description": "Minimum passing audit score (0-100)."},
            },
            "required": ["target"],
            "additionalProperties": False,
        },
    },
    {
        "name": "audit_website",
        "description": "Run Global Website Quality Engineering audit across all routes, shared chrome, 7 viewports, and P0-P3 defects.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "Path to website directory to audit."},
                "mode": {"type": "string", "default": "A", "description": "Audit mode (e.g. A, B, C)."},
                "threshold": {"type": "number", "default": 90.0, "description": "Minimum passing audit score (0-100)."},
            },
            "required": ["target"],
            "additionalProperties": False,
        },
    },
    {
        "name": "check_contrast",
        "description": "Compute WCAG 2.2 contrast ratio and APCA Lc for a foreground/background hex pair.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "fg_hex": {"type": "string", "description": "Foreground hex color (e.g. #111827)."},
                "bg_hex": {"type": "string", "description": "Background hex color (e.g. #FFFFFF)."},
                "min_ratio": {"type": "number", "default": 4.5, "description": "Minimum WCAG contrast ratio."},
            },
            "required": ["fg_hex", "bg_hex"],
            "additionalProperties": False,
        },
    },
    {
        "name": "generate_floorplan",
        "description": "Generate a 12/8/4-column responsive spatial floorplan and ASCII blueprint.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {"type": "string", "description": "Page or screen title."},
                "layout": {
                    "type": "string",
                    "enum": ["landing", "sidebar", "auth"],
                    "default": "landing",
                    "description": "Layout archetype.",
                },
            },
            "required": ["title"],
            "additionalProperties": False,
        },
    },
    {
        "name": "validate_tokens",
        "description": "Validate W3C DTCG tokens and theme contrast pairs (>= 4.5:1).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "tokens_path": {
                    "type": "string",
                    "default": "tokens/tokens.dtcg.json",
                    "description": "Path to W3C DTCG tokens JSON file.",
                },
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "list_findings",
        "description": "List structured UI/UX findings for a target, optionally filtered by severity.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "Path to HTML/CSS file or directory to audit."},
                "severity": {
                    "type": "string",
                    "enum": ["critical", "high", "medium", "low", "info"],
                    "description": "Optional severity filter.",
                },
            },
            "required": ["target"],
            "additionalProperties": False,
        },
    },
]

UIUX_TOOL_NAMES = {t["name"] for t in UIUX_TOOLS}


def call_uiux_tool(
    name: str,
    arguments: Dict[str, Any],
    repo_root: Path = REPO_ROOT,
) -> Dict[str, Any]:
    """Dispatch a unified UI/UX MCP tool call."""
    if name == "audit_page":
        if "target" not in arguments:
            raise ValueError("Missing required argument: 'target'")
        return tool_audit_page(arguments["target"], float(arguments.get("threshold", 90.0)))
    if name == "audit_website":
        if "target" not in arguments:
            raise ValueError("Missing required argument: 'target'")
        return tool_audit_website(
            arguments["target"],
            arguments.get("mode", "A"),
            float(arguments.get("threshold", 90.0)),
        )
    if name == "check_contrast":
        if "fg_hex" not in arguments or "bg_hex" not in arguments:
            raise ValueError("Missing required arguments: 'fg_hex' and 'bg_hex'")
        return tool_check_contrast(
            arguments["fg_hex"],
            arguments["bg_hex"],
            float(arguments.get("min_ratio", 4.5)),
        )
    if name == "generate_floorplan":
        if "title" not in arguments:
            raise ValueError("Missing required argument: 'title'")
        return tool_generate_floorplan(arguments["title"], arguments.get("layout", "landing"))
    if name == "validate_tokens":
        return tool_validate_tokens(
            arguments.get("tokens_path", "tokens/tokens.dtcg.json"),
            repo_root=repo_root,
        )
    if name == "list_findings":
        if "target" not in arguments:
            raise ValueError("Missing required argument: 'target'")
        return tool_list_findings(arguments["target"], arguments.get("severity"))
    raise KeyError(f"Unknown UI/UX tool: '{name}'")
