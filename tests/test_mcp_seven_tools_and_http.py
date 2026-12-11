"""Exhaustive tests for the 7 core OpenClone MCP tools and Streamable HTTP transport."""
from __future__ import annotations

import json
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest.mock import patch

from src.openclone.mcp.http_transport import MAX_BODY_BYTES, create_http_server
from src.openclone.mcp.server import (
    ROOT,
    SERVER_NAME,
    SERVER_VERSION,
    TOOLS,
    OpenCloneMCPServer,
    safe_relative_path,
)

SEVEN_CORE_TOOLS = (
    "openclone_get_status",
    "openclone_search_knowledge",
    "openclone_explain_concept",
    "openclone_run_workflow",
    "openclone_validate_project",
    "openclone_get_guidance",
    "openclone_list_capabilities",
)


class CoreSevenToolsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.server = OpenCloneMCPServer(root=ROOT)

    def test_server_version_matches_version_file(self) -> None:
        repo_version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(SERVER_VERSION, "1.0.0")
        self.assertEqual(SERVER_VERSION, repo_version)

    def test_seven_core_tools_have_annotations(self) -> None:
        by_name = {t["name"]: t for t in TOOLS}
        for name in SEVEN_CORE_TOOLS:
            self.assertIn(name, by_name)
            ann = by_name[name].get("annotations")
            self.assertIsInstance(ann, dict, f"{name} missing annotations")
            self.assertIn("readOnlyHint", ann)
            self.assertIn("destructiveHint", ann)
            self.assertIn("idempotentHint", ann)
            self.assertTrue(ann["readOnlyHint"])
            self.assertFalse(ann["destructiveHint"])
            self.assertTrue(ann["idempotentHint"])

    def test_structured_content_in_tools_call_response(self) -> None:
        resp = self.server.handle_request(
            {
                "jsonrpc": "2.0",
                "id": 10,
                "method": "tools/call",
                "params": {"name": "openclone_get_status", "arguments": {}},
            }
        )
        result = resp["result"]
        self.assertFalse(result["isError"])
        self.assertIn("content", result)
        self.assertIn("structuredContent", result)
        self.assertEqual(result["structuredContent"]["product"], "OpenClone")
        self.assertEqual(result["structuredContent"]["version"], SERVER_VERSION)

    def test_get_status_valid(self) -> None:
        res = self.server.call_tool("openclone_get_status", {})
        self.assertEqual(res["product"], "OpenClone")
        self.assertEqual(res["metrics"]["domains"], 31)
        self.assertEqual(res["metrics"]["engines"], 56)

    def test_search_knowledge_valid_missing_and_boundary(self) -> None:
        ok = self.server.call_tool("openclone_search_knowledge", {"query": "security", "category": "all", "limit": 3})
        self.assertLessEqual(len(ok["results"]), 3)
        self.assertGreater(len(ok["results"]), 0)

        zero_lim = self.server.call_tool("openclone_search_knowledge", {"query": "security", "limit": 0})
        self.assertEqual(zero_lim["results"], [])

        with self.assertRaises(ValueError):
            self.server.call_tool("openclone_search_knowledge", {})

        resp = self.server.handle_request(
            {"jsonrpc": "2.0", "id": 11, "method": "tools/call", "params": {"name": "openclone_search_knowledge", "arguments": {}}}
        )
        self.assertEqual(resp["error"]["code"], -32602)

    def test_explain_concept_valid_missing_invalid_and_traversal(self) -> None:
        ok = self.server.call_tool("openclone_explain_concept", {"concept_id": "E-020"})
        self.assertTrue(ok["found"])

        unknown = self.server.call_tool("openclone_explain_concept", {"concept_id": "NON_EXISTENT_999"})
        self.assertFalse(unknown["found"])

        traversal = self.server.call_tool("openclone_explain_concept", {"concept_id": "../../etc/passwd"})
        self.assertFalse(traversal["found"])

        with self.assertRaises(ValueError):
            self.server.call_tool("openclone_explain_concept", {})

    def test_safe_relative_path_boundary(self) -> None:
        self.assertTrue(safe_relative_path(ROOT / "README.md", ROOT))
        self.assertFalse(safe_relative_path(ROOT.parent / "outside.txt", ROOT))

    def test_run_workflow_valid_missing_and_invalid(self) -> None:
        ok = self.server.call_tool("openclone_run_workflow", {"workflow_id": "WF-013", "action": "inspect"})
        self.assertTrue(ok.get("found", True))

        unknown = self.server.call_tool("openclone_run_workflow", {"workflow_id": "WF-999", "action": "inspect"})
        self.assertFalse(unknown.get("found", False))

        with self.assertRaises(ValueError):
            self.server.call_tool("openclone_run_workflow", {})

    def test_validate_project_valid_and_strict(self) -> None:
        res = self.server.call_tool("openclone_validate_project", {"strict": False})
        self.assertTrue(res["success"])
        self.assertEqual(res["exit_code"], 0)
        strict_res = self.server.call_tool("openclone_validate_project", {"strict": True})
        self.assertTrue(strict_res["success"])
        self.assertEqual(strict_res["exit_code"], 0)

    def test_get_guidance_valid_missing_and_invalid(self) -> None:
        ok = self.server.call_tool("openclone_get_guidance", {"topic": "anti_slop"})
        self.assertIsInstance(ok, dict)

        invalid = self.server.call_tool("openclone_get_guidance", {"topic": "unknown_topic_xyz"})
        self.assertIn("error", invalid)

        with self.assertRaises(ValueError):
            self.server.call_tool("openclone_get_guidance", {})

    def test_list_capabilities_valid_and_filter_variants(self) -> None:
        all_caps = self.server.call_tool("openclone_list_capabilities", {"filter": "all"})
        self.assertIsInstance(all_caps, dict)
        domains_only = self.server.call_tool("openclone_list_capabilities", {"filter": "domains"})
        self.assertIn("domains", domains_only)

    def test_internal_execution_failure_returns_jsonrpc_32603(self) -> None:
        synthetic_secret = "sk-" + "1234567890abcdefghijklmnop"
        with patch.object(self.server, "get_status", side_effect=RuntimeError(f"boom {synthetic_secret}")):
            resp = self.server.handle_request(
                {
                    "jsonrpc": "2.0",
                    "id": 99,
                    "method": "tools/call",
                    "params": {"name": "openclone_get_status", "arguments": {}},
                }
            )
        self.assertEqual(resp["error"]["code"], -32603)
        self.assertNotIn(synthetic_secret, resp["error"]["message"])


class StreamableHTTPTransportTests(unittest.TestCase):
    def _start_server(self, auth_token=None, allowed_origins=None):
        mcp = OpenCloneMCPServer(root=ROOT)
        httpd = create_http_server(
            mcp,
            host="127.0.0.1",
            port=0,
            auth_token=auth_token,
            allowed_origins=allowed_origins,
        )
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        return httpd, t, f"http://127.0.0.1:{httpd.server_address[1]}"

    def _request(self, url: str, method: str = "GET", body=None, headers=None):
        data = None
        req_headers = dict(headers or {})
        if body is not None:
            if isinstance(body, (dict, list)):
                data = json.dumps(body).encode("utf-8")
                req_headers.setdefault("Content-Type", "application/json")
            elif isinstance(body, str):
                data = body.encode("utf-8")
            else:
                data = body
        req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                return resp.status, json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            return exc.code, json.loads(exc.read().decode("utf-8"))

    def test_http_health_initialize_tools_and_origin(self) -> None:
        httpd, thread, base = self._start_server()
        try:
            status, health = self._request(f"{base}/health")
            self.assertEqual(status, 200)
            self.assertEqual(health["status"], "ok")
            self.assertEqual(health["server"], SERVER_NAME)
            self.assertEqual(health["version"], SERVER_VERSION)

            status, init_resp = self._request(
                f"{base}/mcp",
                method="POST",
                body={"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                headers={"Origin": "http://localhost:3000"},
            )
            self.assertEqual(status, 200)
            self.assertEqual(init_resp["result"]["serverInfo"]["version"], SERVER_VERSION)

            status, list_resp = self._request(
                f"{base}/mcp",
                method="POST",
                body={"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
            )
            self.assertEqual(status, 200)
            self.assertEqual(len(list_resp["result"]["tools"]), 55)

            status, call_resp = self._request(
                f"{base}/mcp",
                method="POST",
                body={
                    "jsonrpc": "2.0",
                    "id": 3,
                    "method": "tools/call",
                    "params": {"name": "openclone_get_status", "arguments": {}},
                },
            )
            self.assertEqual(status, 200)
            self.assertIn("structuredContent", call_resp["result"])
            self.assertEqual(call_resp["result"]["structuredContent"]["product"], "OpenClone")

            # Disallowed non-localhost Origin -> 403
            status, err_resp = self._request(
                f"{base}/mcp",
                method="POST",
                body={"jsonrpc": "2.0", "id": 4, "method": "ping", "params": {}},
                headers={"Origin": "https://evil.example.com"},
            )
            self.assertEqual(status, 403)
            self.assertEqual(err_resp["error"]["code"], -32003)

            # Invalid JSON -> 400
            status, parse_err = self._request(
                f"{base}/mcp",
                method="POST",
                body="{bad-json",
                headers={"Content-Type": "application/json"},
            )
            self.assertEqual(status, 400)
            self.assertEqual(parse_err["error"]["code"], -32700)

            # Exceeding 1 MB body limit -> 413
            oversized = b"{" + b" " * (MAX_BODY_BYTES + 10)
            status, size_err = self._request(
                f"{base}/mcp",
                method="POST",
                body=oversized,
                headers={"Content-Type": "application/json"},
            )
            self.assertEqual(status, 413)

            # DELETE /mcp -> 200 closed
            status, del_resp = self._request(f"{base}/mcp", method="DELETE")
            self.assertEqual(status, 200)
            self.assertEqual(del_resp["status"], "closed")
        finally:
            httpd.shutdown()
            httpd.server_close()
            thread.join(timeout=2)

    def test_http_bearer_auth_and_custom_origin_allowlist(self) -> None:
        httpd, thread, base = self._start_server(
            auth_token="super-secret-token",
            allowed_origins=["https://trusted.example.com"],
        )
        try:
            # Missing Bearer token -> 401
            status, unauth = self._request(
                f"{base}/mcp",
                method="POST",
                body={"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                headers={"Origin": "https://trusted.example.com"},
            )
            self.assertEqual(status, 401)
            self.assertEqual(unauth["error"]["code"], -32001)

            # Wrong Bearer token -> 401
            status, bad_auth = self._request(
                f"{base}/mcp",
                method="POST",
                body={"jsonrpc": "2.0", "id": 2, "method": "initialize", "params": {}},
                headers={
                    "Origin": "https://trusted.example.com",
                    "Authorization": "Bearer wrong-token",
                },
            )
            self.assertEqual(status, 401)

            # Valid Bearer token + allowed Origin -> 200
            status, ok = self._request(
                f"{base}/mcp",
                method="POST",
                body={"jsonrpc": "2.0", "id": 3, "method": "initialize", "params": {}},
                headers={
                    "Origin": "https://trusted.example.com",
                    "Authorization": "Bearer super-secret-token",
                },
            )
            self.assertEqual(status, 200)
            self.assertEqual(ok["result"]["serverInfo"]["name"], SERVER_NAME)

            # Non-allowlisted Origin (even localhost) -> 403 when explicit allowlist set
            status, forbidden = self._request(
                f"{base}/mcp",
                method="POST",
                body={"jsonrpc": "2.0", "id": 4, "method": "initialize", "params": {}},
                headers={
                    "Origin": "http://localhost:3000",
                    "Authorization": "Bearer super-secret-token",
                },
            )
            self.assertEqual(status, 403)
        finally:
            httpd.shutdown()
            httpd.server_close()
            thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main()
