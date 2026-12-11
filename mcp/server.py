#!/usr/bin/env python3
"""OpenClone UI/UX MCP Server shim (mcp/server.py).

Delegates to `src.openclone.mcp.uiux_tools` (which is also unified into the main
`src.openclone.mcp.server` MCP server).

Exposes 6 UI/UX tools (backed by 25 specialized static auditors) over MCP stdio (JSON-RPC 2.0):
- audit_page
- audit_website
- check_contrast
- generate_floorplan
- validate_tokens
- list_findings
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Any, Dict

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.openclone.mcp.uiux_tools import (  # noqa: E402
    UIUX_TOOLS,
    call_uiux_tool,
    tool_audit_page,
    tool_audit_website,
    tool_check_contrast,
    tool_generate_floorplan,
    tool_list_findings,
    tool_validate_tokens,
)

TOOLS_REGISTRY: Dict[str, Dict[str, Any]] = {
    tool["name"]: {
        "description": tool["description"],
        "inputSchema": tool["inputSchema"],
        "handler": (lambda args, _name=tool["name"]: call_uiux_tool(_name, args, repo_root=REPO_ROOT)),
    }
    for tool in UIUX_TOOLS
}


def handle_jsonrpc(req: Dict[str, Any]) -> Dict[str, Any]:
    method = req.get("method", "")
    req_id = req.get("id")
    params = req.get("params") or {}

    if method == "initialize":
        version = (
            (REPO_ROOT / "VERSION").read_text(encoding="utf-8").strip()
            if (REPO_ROOT / "VERSION").exists()
            else "1.0.0"
        )
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "openclone-uiux-mcp", "version": version},
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": UIUX_TOOLS}}
    if method == "tools/call":
        name = params.get("name", "")
        args = params.get("arguments") or {}
        if name not in TOOLS_REGISTRY:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unknown tool: {name}"}}
        out = call_uiux_tool(name, args, repo_root=REPO_ROOT)
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"content": [{"type": "text", "text": json.dumps(out, indent=2)}]},
        }
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unsupported method: {method}"}}


def main() -> int:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        req = json.loads(line)
        if "id" not in req:
            continue
        resp = handle_jsonrpc(req)
        sys.stdout.write(json.dumps(resp) + "\n")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
