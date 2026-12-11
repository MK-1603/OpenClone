"""Stdlib Streamable HTTP transport for the OpenClone MCP Server."""
from __future__ import annotations

import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Dict, Iterable, Optional, Set
from urllib.parse import urlparse

MAX_BODY_BYTES = 1024 * 1024  # 1 MiB
_LOCALHOST_HOSTS = {"localhost", "127.0.0.1", "::1"}


def _parse_allowed_origins(allowed_origins: Optional[Iterable[str]] = None) -> Optional[Set[str]]:
    if allowed_origins is not None:
        cleaned = {o.strip().rstrip("/") for o in allowed_origins if o and o.strip()}
        return cleaned if cleaned else None
    env_val = os.environ.get("OPENCLONE_MCP_ALLOWED_ORIGINS", "").strip()
    if not env_val:
        return None
    cleaned = {o.strip().rstrip("/") for o in env_val.split(",") if o.strip()}
    return cleaned if cleaned else None


def is_origin_allowed(origin: Optional[str], allowed_origins: Optional[Set[str]] = None) -> bool:
    """Validate HTTP Origin header against allowlist or localhost-only default."""
    if not origin:
        return True
    normalized = origin.strip().rstrip("/")
    if allowed_origins is not None:
        return normalized in allowed_origins
    parsed = urlparse(normalized)
    if parsed.scheme not in ("http", "https"):
        return False
    return (parsed.hostname or "").lower() in _LOCALHOST_HOSTS


def create_http_server(
    mcp_server: Any,
    host: str = "127.0.0.1",
    port: int = 8765,
    auth_token: Optional[str] = None,
    allowed_origins: Optional[Iterable[str]] = None,
) -> ThreadingHTTPServer:
    """Create a ThreadingHTTPServer bound to host:port serving MCP Streamable HTTP."""
    resolved_token = auth_token if auth_token is not None else (os.environ.get("OPENCLONE_MCP_TOKEN") or None)
    resolved_origins = _parse_allowed_origins(allowed_origins)

    class MCPHTTPRequestHandler(BaseHTTPRequestHandler):
        server_version = "OpenCloneMCP/1.0.0"

        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            return  # Suppress noisy stderr access logs

        def _drain_body(self, cap: int = MAX_BODY_BYTES + 65536) -> None:
            raw_len = self.headers.get("Content-Length")
            if not raw_len:
                return
            try:
                remaining = int(raw_len)
            except ValueError:
                return
            if remaining <= 0 or remaining > cap:
                return
            while remaining > 0:
                chunk = self.rfile.read(min(remaining, 65536))
                if not chunk:
                    break
                remaining -= len(chunk)

        def _send_json(self, status: int, payload: Any, extra_headers: Optional[Dict[str, str]] = None) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            origin = self.headers.get("Origin")
            if origin and is_origin_allowed(origin, resolved_origins):
                self.send_header("Access-Control-Allow-Origin", origin)
                self.send_header("Vary", "Origin")
            if extra_headers:
                for k, v in extra_headers.items():
                    self.send_header(k, v)
            self.end_headers()
            self.wfile.write(body)

        def _send_jsonrpc_error(
            self,
            status: int,
            code: int,
            message: str,
            req_id: Any = None,
            extra_headers: Optional[Dict[str, str]] = None,
        ) -> None:
            self._send_json(
                status,
                {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}},
                extra_headers=extra_headers,
            )

        def _check_origin(self) -> bool:
            origin = self.headers.get("Origin")
            if not is_origin_allowed(origin, resolved_origins):
                self._send_jsonrpc_error(403, -32003, "Forbidden: Origin not allowed")
                return False
            return True

        def _check_auth(self) -> bool:
            if not resolved_token:
                return True
            auth_header = self.headers.get("Authorization") or ""
            if not auth_header.startswith("Bearer "):
                self._send_jsonrpc_error(
                    401,
                    -32001,
                    "Unauthorized: Bearer token required",
                    extra_headers={"WWW-Authenticate": "Bearer"},
                )
                return False
            provided = auth_header[len("Bearer "):].strip()
            if not hmac.compare_digest(provided.encode("utf-8"), resolved_token.encode("utf-8")):
                self._send_jsonrpc_error(
                    401,
                    -32001,
                    "Unauthorized: Invalid Bearer token",
                    extra_headers={"WWW-Authenticate": "Bearer"},
                )
                return False
            return True

        def do_OPTIONS(self) -> None:  # noqa: N802
            if not self._check_origin():
                return
            self.send_response(204)
            origin = self.headers.get("Origin")
            if origin:
                self.send_header("Access-Control-Allow-Origin", origin)
                self.send_header("Vary", "Origin")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, Mcp-Session-Id")
            self.end_headers()

        def do_GET(self) -> None:  # noqa: N802
            if not self._check_origin():
                return
            path = urlparse(self.path).path
            if path == "/health":
                from src.openclone.mcp.server import SERVER_NAME, SERVER_VERSION

                self._send_json(200, {"status": "ok", "server": SERVER_NAME, "version": SERVER_VERSION})
                return
            self._send_jsonrpc_error(404, -32601, f"Not found: {path}")

        def do_DELETE(self) -> None:  # noqa: N802
            if not self._check_origin() or not self._check_auth():
                return
            path = urlparse(self.path).path
            if path == "/mcp":
                self._send_json(200, {"status": "closed"})
                return
            self._send_jsonrpc_error(404, -32601, f"Not found: {path}")

        def do_POST(self) -> None:  # noqa: N802
            if not self._check_origin():
                self._drain_body()
                return
            if not self._check_auth():
                self._drain_body()
                return
            path = urlparse(self.path).path
            if path != "/mcp":
                self._drain_body()
                self._send_jsonrpc_error(404, -32601, f"Not found: {path}")
                return

            raw_len = self.headers.get("Content-Length")
            if raw_len is None:
                self._send_jsonrpc_error(411, -32600, "Length Required: Content-Length header missing")
                return
            try:
                content_length = int(raw_len)
            except ValueError:
                self._send_jsonrpc_error(400, -32600, "Invalid Content-Length header")
                return
            if content_length < 0:
                self._send_jsonrpc_error(400, -32600, "Invalid negative Content-Length")
                return
            if content_length > MAX_BODY_BYTES:
                self._drain_body()
                self._send_jsonrpc_error(
                    413,
                    -32600,
                    f"Payload Too Large: exceeds {MAX_BODY_BYTES} bytes",
                    extra_headers={"Connection": "close"},
                )
                return

            raw_body = self.rfile.read(content_length)
            try:
                req = json.loads(raw_body.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                self._send_jsonrpc_error(400, -32700, "Parse error: invalid JSON")
                return

            if not isinstance(req, dict):
                self._send_jsonrpc_error(400, -32600, "Invalid Request: expected JSON object")
                return

            resp = mcp_server.handle_request(req)
            self._send_json(200, resp)

    return ThreadingHTTPServer((host, port), MCPHTTPRequestHandler)


def run_http_server(
    mcp_server: Any,
    host: str = "127.0.0.1",
    port: int = 8765,
    auth_token: Optional[str] = None,
    allowed_origins: Optional[Iterable[str]] = None,
) -> None:
    """Start and block serving MCP Streamable HTTP until KeyboardInterrupt."""
    httpd = create_http_server(
        mcp_server,
        host=host,
        port=port,
        auth_token=auth_token,
        allowed_origins=allowed_origins,
    )
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
