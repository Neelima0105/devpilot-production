from pathlib import Path
import subprocess
from app.config import WORKSPACE

class LocalToolAdapter:
    def _project_root(self, project_name: str) -> Path:
        root = (WORKSPACE / project_name).resolve()
        if not str(root).startswith(str(WORKSPACE)):
            raise ValueError("Unsafe project path")
        root.mkdir(parents=True, exist_ok=True)
        return root

    def _safe_path(self, project_name: str, relative_path: str) -> Path:
        root = self._project_root(project_name)
        path = (root / relative_path).resolve()
        if not str(path).startswith(str(root)):
            raise ValueError("Unsafe path")
        return path

    def call(self, tool_name: str, args: dict):
        return getattr(self, tool_name)(**args)

    def write_file(self, project_name: str, relative_path: str, content: str):
        path = self._safe_path(project_name, relative_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return {"status": "written", "path": str(path)}

    def read_file(self, project_name: str, relative_path: str):
        path = self._safe_path(project_name, relative_path)
        return {"status": "ok" if path.exists() else "missing", "content": path.read_text(encoding="utf-8") if path.exists() else ""}

    def list_files(self, project_name: str):
        root = self._project_root(project_name)
        return [str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()]

    def run_pytest(self, project_name: str):
        root = self._project_root(project_name)
        result = subprocess.run(["python", "-m", "pytest", "-q"], cwd=root, capture_output=True, text=True, timeout=45)
        return {"returncode": result.returncode, "stdout": result.stdout, "stderr": result.stderr}
