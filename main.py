"""
Minimal FastMCP 2.0 server that exposes a single resource: project_info.md

How to run (PowerShell):
  1) Install deps:   uv pip install -e .    or    pip install -e .
  2) Start server:   python main.py

The server will announce itself over stdio as an MCP server.
"""

from pathlib import Path

try:
    # fastmcp 2.x
    from fastmcp import FastMCP
except ImportError as e:
    raise SystemExit(
        "fastmcp is not installed. Run: pip install 'fastmcp>=2.0,<3.0'"
    ) from e


APP_NAME = "project-info-mcp"
mcp = FastMCP(APP_NAME, version="0.1.0")

PROJECT_INFO_PATH = Path(__file__).parent / "project_info.md"


# FastMCP expects the first argument to be a valid URI, not a bare name.
# Use an MCP-style URI so pydantic validation passes and clients can reference it.
@mcp.resource("mcp://project-info-mcp/project_info", mime_type="text/markdown")
def project_info_resource() -> str:
    """Return the contents of project_info.md as a text/markdown resource."""
    try:
        return PROJECT_INFO_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        return "# project_info.md not found\nPlease create the file in the project root."


def main() -> None:
    # Start the MCP server on stdio
    mcp.run()


if __name__ == "__main__":
    main()
