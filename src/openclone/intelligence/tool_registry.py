"""OpenClone Universal ToolRegistry for external tool lifecycle, permissions, and health checks."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional
import shutil
import subprocess


class ToolCategory(str, Enum):
    CLI = "cli"
    MCP_SERVER = "mcp_server"
    PYTHON_PACKAGE = "python_package"
    NODE_PACKAGE = "node_package"
    SYSTEM_BINARY = "system_binary"
    INTERNAL_UTILITY = "internal_utility"


class ToolStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    MISSING_DEPENDENCY = "MISSING_DEPENDENCY"
    UNINSTALLED = "UNINSTALLED"
    PERMISSION_DENIED = "PERMISSION_DENIED"
    HEALTH_CHECK_FAILED = "HEALTH_CHECK_FAILED"
    DISABLED = "DISABLED"


@dataclass
class ToolDescriptor:
    """Specification of an external tool executable or server."""
    id: str
    name: str
    version: str
    category: ToolCategory
    description: str
    executable_name: Optional[str] = None
    required_permissions: List[str] = field(default_factory=lambda: ["read"])
    supported_os: List[str] = field(default_factory=lambda: ["windows", "linux", "darwin"])
    install_instructions: str = ""
    update_instructions: str = ""
    health_check_command: Optional[List[str]] = None
    enabled: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)

    def check_health(self) -> ToolStatus:
        """Run health check to verify tool presence and responsiveness."""
        if not self.enabled:
            return ToolStatus.DISABLED
        if self.executable_name:
            if not shutil.which(self.executable_name):
                return ToolStatus.UNINSTALLED
        if self.health_check_command:
            try:
                res = subprocess.run(
                    self.health_check_command,
                    capture_output=True,
                    text=True,
                    timeout=5,
                )
                if res.returncode == 0:
                    return ToolStatus.AVAILABLE
                return ToolStatus.HEALTH_CHECK_FAILED
            except Exception:
                return ToolStatus.HEALTH_CHECK_FAILED
        return ToolStatus.AVAILABLE


class ToolRegistry:
    """Central registry tracking all external and integrated engineering tools."""

    def __init__(self):
        self._tools: Dict[str, ToolDescriptor] = {}
        self._populate_canonical_tools()

    def register(self, tool: ToolDescriptor) -> None:
        self._tools[tool.id] = tool

    def get(self, tool_id: str) -> Optional[ToolDescriptor]:
        return self._tools.get(tool_id)

    def list_all(self, category: Optional[ToolCategory] = None) -> List[ToolDescriptor]:
        tools = list(self._tools.values())
        if category:
            tools = [t for t in tools if t.category == category]
        return sorted(tools, key=lambda t: t.id)

    def verify_dependencies(self, required_tool_ids: List[str]) -> Dict[str, ToolStatus]:
        """Verify statuses of multiple tool dependencies."""
        statuses = {}
        for tid in required_tool_ids:
            tool = self.get(tid)
            if not tool:
                statuses[tid] = ToolStatus.UNINSTALLED
            else:
                statuses[tid] = tool.check_health()
        return statuses

    def _populate_canonical_tools(self) -> None:
        """Populate canonical system and external tools."""
        canonical_tools = [
            ToolDescriptor(
                id="tool-git",
                name="Git Version Control",
                version="2.x",
                category=ToolCategory.SYSTEM_BINARY,
                description="Distributed version control system.",
                executable_name="git",
                health_check_command=["git", "--version"],
            ),
            ToolDescriptor(
                id="tool-python",
                name="Python 3 Runtime",
                version="3.10+",
                category=ToolCategory.SYSTEM_BINARY,
                description="Python interpreter for execution and testing.",
                executable_name="python",
                health_check_command=["python", "--version"],
            ),
            ToolDescriptor(
                id="tool-openclone-mcp",
                name="OpenClone MCP Server",
                version="2.0.0",
                category=ToolCategory.MCP_SERVER,
                description="Core Model Context Protocol server exposing 32+ engineering tools.",
                required_permissions=["mcp_stdio", "read_repo"],
            ),
            ToolDescriptor(
                id="tool-scrapling-crawler",
                name="Scrapling Crawler Utility",
                version="0.2.x",
                category=ToolCategory.PYTHON_PACKAGE,
                description="Resilient HTTP and headless dynamic web scraper.",
                required_permissions=["network_http", "sandbox_process"],
                install_instructions="pip install scrapling",
            ),
            ToolDescriptor(
                id="tool-graphify-engine",
                name="Graphify AST Engine",
                version="0.1.x",
                category=ToolCategory.PYTHON_PACKAGE,
                description="AST parser and knowledge graph constructor.",
                required_permissions=["read_filesystem"],
                install_instructions="pip install networkx tree-sitter",
            ),
            ToolDescriptor(
                id="tool-rea-disassembler",
                name="REA Binary Analyzer",
                version="0.1.x",
                category=ToolCategory.CLI,
                description="Reverse engineering inspection and control flow extraction.",
                required_permissions=["execute_binary", "sandbox_process", "authorization_digest"],
            ),
            ToolDescriptor(
                id="tool-mermaid-cli",
                name="Mermaid CLI Renderer",
                version="10.x",
                category=ToolCategory.NODE_PACKAGE,
                description="Converts Mermaid diagram markdown to SVG/PNG raster graphics.",
                executable_name="mmdc",
                health_check_command=["mmdc", "--version"],
                install_instructions="npm install -g @mermaid-js/mermaid-cli",
            ),
        ]
        for t in canonical_tools:
            self.register(t)
