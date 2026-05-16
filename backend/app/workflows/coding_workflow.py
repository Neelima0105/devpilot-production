from uuid import uuid4
from app.agents.planner_agent import run_planner
from app.agents.rag_agent import run_rag_agent
from app.agents.coder_agent import run_coder
from app.agents.test_agent import run_test_agent
from app.agents.reviewer_agent import run_reviewer
from app.agents.security_agent import run_security_agent
from app.agents.fixer_agent import run_fixer
from app.mcp_client.client import MCPToolClient
from app.config import settings

class CodingWorkflow:
    def __init__(self):
        self.tools = MCPToolClient()

    def run(self, user_request: str, project_name: str, use_rag: bool = True, run_tests: bool = True) -> dict:
        run_id = str(uuid4())
        trace = []
        plan = run_planner(user_request)
        trace.append({"agent": "planner", "output": plan})
        rag_context = run_rag_agent(user_request) if use_rag else []
        trace.append({"agent": "rag", "output": rag_context})
        code_bundle = run_coder(user_request, plan, rag_context)
        files = code_bundle.get("files", [])
        trace.append({"agent": "coder", "output": [f["path"] for f in files]})
        test_bundle = run_test_agent(user_request, files)
        existing = {f["path"] for f in files}
        files.extend([f for f in test_bundle.get("files", []) if f["path"] not in existing])
        trace.append({"agent": "test_agent", "output": [f["path"] for f in test_bundle.get("files", [])]})
        for file in files:
            self.tools.call("write_file", {"project_name": project_name, "relative_path": file["path"], "content": file["content"]})
        test_result = self.tools.call("run_pytest", {"project_name": project_name}) if run_tests else {"returncode": None, "stdout": "Skipped", "stderr": ""}
        trace.append({"agent": "mcp_tools.run_pytest", "output": test_result})
        review = run_reviewer(files)
        security = run_security_agent(files)
        trace.append({"agent": "reviewer", "output": review})
        trace.append({"agent": "security", "output": security})
        attempts = 0
        while run_tests and test_result.get("returncode") != 0 and attempts < settings.max_fix_attempts:
            attempts += 1
            fixed = run_fixer(user_request, files, test_result, review, security)
            files = fixed["files"]
            for file in files:
                self.tools.call("write_file", {"project_name": project_name, "relative_path": file["path"], "content": file["content"]})
            test_result = self.tools.call("run_pytest", {"project_name": project_name})
            trace.append({"agent": f"fixer_attempt_{attempts}", "output": {"notes": fixed["notes"], "test": test_result}})
        generated_files = self.tools.call("list_files", {"project_name": project_name})
        overall_score = self._score(test_result, review, security)
        return {"run_id": run_id, "project_name": project_name, "plan": plan, "rag_sources": rag_context, "generated_files": generated_files, "test_result": test_result, "review": review, "security": security, "overall_score": overall_score, "trace": trace}

    def _score(self, test_result, review, security):
        test_score = 1.0 if test_result.get("returncode") == 0 else 0.3
        return round((test_score * 0.45) + (review.get("score", 0.7) * 0.25) + (security.get("score", 0.7) * 0.30), 3)
