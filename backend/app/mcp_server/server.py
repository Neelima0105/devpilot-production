from pathlib import Path
import subprocess
from typing import Any
from mcp.server.fastmcp import FastMCP
from app.config import WORKSPACE

mcp = FastMCP("devpilot-production-tools")

def _project_root(project_name: str) -> Path:
    if not project_name.replace("-", "").replace("_", "").isalnum():
        raise ValueError("Invalid project name")
    root = (WORKSPACE / project_name).resolve()
    if not str(root).startswith(str(WORKSPACE)):
        raise ValueError("Unsafe project path")
    root.mkdir(parents=True, exist_ok=True)
    return root

def _safe_path(project_name: str, relative_path: str) -> Path:
    root = _project_root(project_name)
    path = (root / relative_path).resolve()
    if not str(path).startswith(str(root)):
        raise ValueError("Unsafe relative path")
    return path

@mcp.tool()
def write_file(project_name: str, relative_path: str, content: str) -> dict[str, Any]:
    """Write a file inside the sandboxed generated project directory."""
    path = _safe_path(project_name, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return {"status": "written", "path": str(path)}

@mcp.tool()
def read_file(project_name: str, relative_path: str) -> dict[str, Any]:
    """Read a file from the sandboxed generated project directory."""
    path = _safe_path(project_name, relative_path)
    if not path.exists():
        return {"status": "missing", "path": str(path), "content": ""}
    return {"status": "ok", "path": str(path), "content": path.read_text(encoding="utf-8")}

@mcp.tool()
def list_files(project_name: str) -> list[str]:
    """List files in a generated project."""
    root = _project_root(project_name)
    return [str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()]

@mcp.tool()
def run_pytest(project_name: str) -> dict[str, Any]:
    """Run pytest inside a generated project."""
    root = _project_root(project_name)
    result = subprocess.run(["python", "-m", "pytest", "-q"], cwd=root, capture_output=True, text=True, timeout=45)
    return {"returncode": result.returncode, "stdout": result.stdout, "stderr": result.stderr}

if __name__ == "__main__":
    mcp.run()
