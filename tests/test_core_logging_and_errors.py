"""Exhaustive Automated Test Suite for OpenClone Phase 1 Foundation.

Covers:
1. Canonical base exception identity and re-export.
2. Dual-inheritance constructor execution, attributes, and MRO.
3. Provider exception compatibility and hierarchy.
4. Handler-level secret redaction across log records.
5. Multiple handlers and descendant logger propagation.
6. Host handler preservation and root capture behavior.
7. Exception traceback redaction before sink.
8. Nested structured data sanitization and caller immutability.
9. Formatter fallback safety on non-serializable objects.
10. Root and child execution context lifecycle.
11. Exception-safe context restoration.
12. Thread-pool context propagation via run_in_executor_with_context.
13. Diagnostic data sanitization vs public serialization allowlist.
14. MCP error classification (protocol vs tool error vs crash).
"""
from __future__ import annotations

import asyncio
import io
import json
import logging
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Dict

import pytest

from src.openclone.core.errors import (
    ErrorCategory,
    ErrorCode,
    OpenCloneError,
    OpenCloneProviderError,
    OpenCloneRuntimeError,
    OpenCloneSecurityError,
    OpenCloneValidationError,
)
from src.openclone.core.policy import Phase0BoundaryViolation
from src.openclone.logging.config import get_logger, setup_logging
from src.openclone.logging.context import (
    child_execution_context,
    get_correlation_id,
    get_parent_span_id,
    get_request_id,
    root_execution_context,
    run_in_executor_with_context,
)
from src.openclone.logging.formatters import StructuredJsonFormatter
from src.openclone.logging.redaction import redact, sanitize_data
from src.openclone.mcp.server import OpenCloneMCPServer
from src.openclone.memory.schema import SchemaValidationError
from src.openclone.memory.security.guardrails import MemorySecurityError
from src.openclone.mie.contracts import (
    CircuitBreakerOpenError,
    ProviderAuthenticationError,
    ProviderError,
    ProviderRateLimitError,
    ProviderTimeoutError,
)
from src.openclone.runtime.workforce import OpenCloneError as WorkforceOpenCloneError
from src.openclone.security.agent_gateway import AgentSecurityViolationError
from src.openclone.security.database import DatabaseSecurityError
from src.openclone.security.env import SecurityValidationError
from src.openclone.security.firewall import FirewallSecurityError, SSRFSecurityError
from src.openclone.security.monitoring import SecurityLedgerTamperError
from src.openclone.security.waf import WafSecurityError


# 1. Canonical Base Exception Identity
def test_canonical_base_exception():
    assert OpenCloneError is WorkforceOpenCloneError
    err = OpenCloneError("System runtime issue")
    assert isinstance(err, Exception)
    assert err.code == ErrorCode.ERR_SYS_GENERAL.value
    assert err.category == ErrorCategory.SYSTEM.value
    assert str(err) == "System runtime issue"


# 2. Dual-Inheritance Constructor Execution & Attributes
def test_dual_inheritance_constructor_execution():
    p = Phase0BoundaryViolation("Phase 0 breach", operation="write_code", audit_code="ERR_CUSTOM_PHASE0")
    assert isinstance(p, PermissionError)
    assert isinstance(p, OpenCloneSecurityError)
    assert isinstance(p, OpenCloneError)
    assert p.args == ("Phase 0 breach",)
    assert str(p) == "Phase 0 breach"
    assert p.operation == "write_code"
    assert p.audit_code == "ERR_CUSTOM_PHASE0"
    assert p.code == "ERR-SEC-001"
    assert p.category == "SECURITY"

    s = SchemaValidationError("Field missing: 'id'")
    assert isinstance(s, ValueError)
    assert isinstance(s, OpenCloneValidationError)
    assert isinstance(s, OpenCloneError)
    assert s.args == ("Field missing: 'id'",)
    assert str(s) == "Field missing: 'id'"
    assert s.code == "ERR-VAL-001"
    assert s.category == "VALIDATION"

    m = MemorySecurityError("Scope violation")
    assert isinstance(m, PermissionError)
    assert isinstance(m, OpenCloneSecurityError)
    assert m.code == "ERR-SEC-009"

    e = SecurityValidationError("Invalid environment key")
    assert isinstance(e, ValueError)
    assert isinstance(e, OpenCloneSecurityError)
    assert e.code == "ERR-SEC-008"


# 3. Provider Exception Compatibility & Hierarchy
def test_provider_error_hierarchy_and_attributes():
    base = ProviderError("Gateway timeout", "openai", status_code=504, retryable=True)
    assert isinstance(base, OpenCloneProviderError)
    assert base.provider_id == "openai"
    assert base.status_code == 504
    assert base.retryable is True
    assert base.code == "ERR-MIE-001"
    assert str(base) == "[openai] Gateway timeout (status: 504)"

    rate = ProviderRateLimitError("Quota exhausted", "anthropic", retry_after_s=45.5)
    assert isinstance(rate, ProviderError)
    assert rate.status_code == 429
    assert rate.retryable is True
    assert rate.retry_after_s == 45.5
    assert rate.code == "ERR-MIE-002"

    auth = ProviderAuthenticationError("Bad token", "gemini")
    assert auth.status_code == 401
    assert auth.retryable is False
    assert auth.code == "ERR-MIE-004"

    timeout = ProviderTimeoutError("Read timeout", "ollama")
    assert timeout.status_code == 408
    assert timeout.retryable is True
    assert timeout.code == "ERR-MIE-003"

    cb = CircuitBreakerOpenError("mistral", cooldown_remaining_s=12.4)
    assert cb.status_code == 503
    assert cb.code == "ERR-MIE-005"
    assert cb.cooldown_remaining_s == 12.4


# 4. Handler-Level Redaction on Messages and Arguments
def test_handler_level_redaction():
    sink = io.StringIO()
    logger = setup_logging(level=logging.INFO, format_type="json", destination=sink, force_reconfigure=True)

    ant_key = "sk-" + "ant-" + "api03-abcdef123456789012345678"
    gh_token = "gh" + "p_111122223333444455556666777788889999"

    with root_execution_context(correlation_id="corr_test_redact"):
        logger.info(f"Connecting with key {ant_key}")
        logger.info("User token: %s", gh_token)

    output = sink.getvalue()
    assert "sk-ant-api03-" not in output
    assert "[REDACTED-API-KEY]" in output
    assert "ghp_11112222" not in output
    assert "[REDACTED-GITHUB-TOKEN]" in output


# 5. Multiple Handlers & Descendant Logger Propagation
def test_descendant_logger_redaction():
    sink = io.StringIO()
    setup_logging(level=logging.INFO, format_type="json", destination=sink, force_reconfigure=True)

    child_logger = get_logger("runtime.workforce.worker")
    child_logger.info("Worker AWS cred: AKIAIOSFODNN7EXAMPLE")

    output = sink.getvalue()
    assert "AKIAIOSFODNN7EXAMPLE" not in output
    assert "[REDACTED-AWS-KEY]" in output


# 6. Host Handler Preservation & Root Capture Behavior
def test_host_handler_preservation():
    root = logging.getLogger()
    host_sink = io.StringIO()
    host_handler = logging.StreamHandler(host_sink)
    host_handler._is_host_mock = True
    root.addHandler(host_handler)

    try:
        openclone_sink = io.StringIO()
        setup_logging(level=logging.INFO, destination=openclone_sink, capture_root=False, force_reconfigure=True)

        # Host handler must not have been removed
        assert any(getattr(h, "_is_host_mock", False) for h in root.handlers)

        # Log from openclone logger: does not bubble to host root by default
        oc_logger = get_logger("core")
        oc_logger.info("OpenClone isolated message")
        assert "OpenClone isolated message" not in host_sink.getvalue()
        assert "OpenClone isolated message" in openclone_sink.getvalue()
    finally:
        root.removeHandler(host_handler)


# 7. Exception Traceback Redaction
def test_traceback_redaction_before_sink():
    sink = io.StringIO()
    logger = setup_logging(level=logging.INFO, format_type="json", destination=sink, force_reconfigure=True)

    try:
        secret_var = "AI" + "zaSyD-1234567890abcdef1234567890abcde"
        raise ValueError(f"Failed with key {secret_var}")
    except ValueError:
        logger.exception("An exception occurred")

    output = sink.getvalue()
    assert "AIzaSyD-1234567890abcdef" not in output
    assert "[REDACTED-GOOGLE-KEY]" in output


# 8. Extra Structured Fields Sanitization & Caller Immutability
def test_extra_structured_fields_immutability():
    sink = io.StringIO()
    logger = setup_logging(level=logging.INFO, format_type="json", destination=sink, force_reconfigure=True)

    openai_key = "sk-" + "12345678901234567890123456"
    original_dict = {
        "user": "developer",
        "creds": {
            "token": openai_key,
            "active": True,
        }
    }

    logger.info("Contextual event", extra={"metadata": original_dict})

    # Assert caller-owned dictionary was NOT mutated in-place
    assert original_dict["creds"]["token"] == openai_key

    # Assert sink output received redacted copy
    output = sink.getvalue()
    assert openai_key not in output
    assert "[REDACTED-API-KEY]" in output


# 9. Formatter Fallback Safety on Non-Serializable Object
def test_formatter_fallback_safety():
    class UnserializableObject:
        def __repr__(self):
            raise RuntimeError("Corrupted repr")

    formatter = StructuredJsonFormatter()
    record = logging.LogRecord("test", logging.INFO, "test.py", 10, "Hello", (), None)
    record.bad_obj = UnserializableObject()

    formatted = formatter.format(record)
    data = json.loads(formatted)
    assert data["level"] == "INFO" or data["level"] == "ERROR"
    assert "timestamp" in data


# 10. Root and Child Execution Context Lifecycle
def test_root_and_child_execution_context_lifecycle():
    assert get_correlation_id() == "none"

    with root_execution_context(correlation_id="corr_root_123", worker_id="planner") as root_cid:
        assert root_cid == "corr_root_123"
        assert get_correlation_id() == "corr_root_123"
        root_rid = get_request_id()

        with child_execution_context(worker_id="coder") as child_rid:
            # Child preserves root correlation ID
            assert get_correlation_id() == "corr_root_123"
            assert get_request_id() == child_rid
            assert get_parent_span_id() == root_rid

        # Restores parent context on exit
        assert get_correlation_id() == "corr_root_123"
        assert get_request_id() == root_rid

    # Cleaned up on root exit
    assert get_correlation_id() == "none"


# 11. Exception-Safe Context Restoration
def test_child_context_exception_restoration():
    with root_execution_context(correlation_id="corr_parent") as parent_cid:
        root_rid = get_request_id()
        try:
            with child_execution_context(worker_id="task_worker"):
                raise RuntimeError("Worker crashed")
        except RuntimeError:
            pass

        # Context must be fully restored despite the exception
        assert get_correlation_id() == "corr_parent"
        assert get_request_id() == root_rid


# 12. Thread-Pool Context Propagation
def test_thread_executor_context_propagation():
    def worker_fn(expected_cid: str):
        return get_correlation_id() == expected_cid

    with root_execution_context(correlation_id="corr_thread_test"):
        with ThreadPoolExecutor(max_workers=2) as executor:
            future = run_in_executor_with_context(executor, worker_fn, "corr_thread_test")
            result = future.result()
            assert result is True


# 13. Async Concurrency Isolation
def test_async_concurrency_isolation():
    async def main():
        async def task(cid: str):
            with root_execution_context(correlation_id=cid):
                await asyncio.sleep(0.01)
                return get_correlation_id()

        return await asyncio.gather(
            task("corr_async_1"),
            task("corr_async_2"),
            task("corr_async_3"),
        )

    results = asyncio.run(main())
    assert results == ["corr_async_1", "corr_async_2", "corr_async_3"]


# 14. Diagnostic Data Sanitization vs Public Serialization
def test_diagnostic_sanitization_vs_public_serialization():
    db_secret = "sk-" + "99999999999999999999"
    gh_secret = "gh" + "p_999999999999999999999999999999999999"
    cause_err = ValueError(f"Database connection failed for token={db_secret}")
    err = OpenCloneError(
        message="Internal file write failed at /var/secrets/key.txt",
        code="ERR-SEC-001",
        category="SECURITY",
        safe_message="Failed to write restricted file.",
        diagnostic_details={"secret": gh_secret, "port": 5432},
        cause=cause_err,
    )

    # Public serialization: strictly allowlisted, no diagnostic details or causes
    public = err.to_public_dict()
    assert public["error"] == "OpenCloneError"
    assert public["code"] == "ERR-SEC-001"
    assert public["category"] == "SECURITY"
    assert public["message"] == "Failed to write restricted file."
    assert "diagnostic_details" not in public
    assert "cause" not in public
    assert "/var/secrets" not in public["message"]

    # Diagnostic serialization: internal details sanitized, causes safely represented
    diag = err.to_diagnostic_dict()
    assert diag["diagnostic_details"]["secret"] == "[REDACTED-GITHUB-TOKEN]"
    assert diag["diagnostic_details"]["port"] == 5432
    assert "sk-" not in diag["cause"]
    assert "[REDACTED-API-KEY]" in diag["cause"]


# 15. MCP Tool Execution vs Protocol Error Classification
def test_mcp_error_classification():
    server = OpenCloneMCPServer()

    # 1. Missing tool -> Protocol error -32601
    resp_missing = server.handle_request({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": "non_existent_tool", "arguments": {}},
    })
    assert "error" in resp_missing
    assert resp_missing["error"]["code"] == -32601

    # 2. Missing required parameter -> Protocol error -32602
    resp_param = server.handle_request({
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/call",
        "params": {"name": "openclone_search_knowledge", "arguments": {}},
    })
    assert "error" in resp_param
    assert resp_param["error"]["code"] == -32602

    # 3. Successful tool execution
    resp_ok = server.handle_request({
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {"name": "openclone_get_status", "arguments": {}},
    })
    assert resp_ok["result"]["isError"] is False
    assert "content" in resp_ok["result"]
