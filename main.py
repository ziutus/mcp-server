"""
Minimal FastMCP 2.0 server that exposes a single resource: project_info.md

Now uses FastMCP's built-in HTTP transport (no separate FastAPI server).

How to run (PowerShell):
  1) Install deps:   uv pip install -e .    or    pip install -e .
  2) Start server:   python main.py

The server will listen on HTTP http://127.0.0.1:8000 as an MCP server.
"""

from pathlib import Path
from typing import Optional

try:
    # fastmcp 2.x
    from fastmcp import FastMCP
except ImportError as e:
    raise SystemExit(
        "fastmcp is not installed. Run: pip install 'fastmcp>=2.0,<3.0'"
    ) from e

# No extra HTTP framework required; FastMCP provides HTTP transport
_http_import_error: Optional[Exception] = None


APP_NAME = "project-info-mcp"
mcp = FastMCP(APP_NAME, version="0.1.0")

PROJECT_INFO_PATH = Path(__file__).parent / "project_info.md"
PROMPT1_PATH = Path(__file__).parent / "prompts" / "prompt1.txt"


# FastMCP expects the first argument to be a valid URI, not a bare name.
# Use an MCP-style URI so pydantic validation passes and clients can reference it.
@mcp.resource("mcp://project-info-mcp/project_info", mime_type="text/markdown")
def project_info_resource() -> str:
    """Return the contents of project_info.md as a text/markdown resource."""
    try:
        return PROJECT_INFO_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        return "# project_info.md not found\nPlease create the file in the project root."


@mcp.prompt()
def prompt1() -> list[dict]:
    """Przykładowy prompt z pliku prompt1.txt"""
    try:
        content = PROMPT1_PATH.read_text(encoding="utf-8")
        return [{"role": "user", "content": content}]
    except FileNotFoundError:
        return [{"role": "user", "content": "Prompt file not found"}]

def main() -> None:
    # Start the MCP server over HTTP transport
    # Example parity with: mcp.run(transport="http", port=8000)
    mcp.run(transport="sse", port=8000, host="0.0.0.0")


if __name__ == "__main__":
    main()
