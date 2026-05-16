import json
import re
from app.llm_client import llm

FALLBACK_TESTS = {"files": [{"path": "tests/test_main.py", "content": "from fastapi.testclient import TestClient\nfrom main import app\n\nclient = TestClient(app)\n\ndef test_health():\n    r = client.get('/health')\n    assert r.status_code == 200\n"}]}

def run_test_agent(user_request: str, files: list[dict]) -> dict:
    existing = "\n".join([f["path"] for f in files])
    prompt = f"""Create pytest tests for task: {user_request}
Existing files: {existing}
Return ONLY JSON: {{"files":[{{"path":"tests/test_main.py","content":"..."}}]}}
"""
    text = llm.complete(prompt, system="You are a pytest expert. Return JSON only.")
    match = re.search(r"\{.*\}", text, flags=re.S)
    if match:
        try:
            return json.loads(match.group(0))
        except Exception:
            pass
    return FALLBACK_TESTS
