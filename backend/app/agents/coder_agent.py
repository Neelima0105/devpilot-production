import json
import re
from app.llm_client import llm

DEFAULT_FILES = {
    "files": [
        {"path": "main.py", "content": "from fastapi import FastAPI\n\napp = FastAPI()\n\n@app.get('/health')\ndef health():\n    return {'status': 'ok'}\n"},
        {"path": "tests/test_main.py", "content": "from fastapi.testclient import TestClient\nfrom main import app\n\nclient = TestClient(app)\n\ndef test_health():\n    response = client.get('/health')\n    assert response.status_code == 200\n    assert response.json()['status'] == 'ok'\n"},
        {"path": "requirements.txt", "content": "fastapi\nuvicorn\npytest\nhttpx\n"},
    ]
}

def _extract_json(text: str) -> dict:
    match = re.search(r"\{.*\}", text, flags=re.S)
    if not match:
        return DEFAULT_FILES
    try:
        return json.loads(match.group(0))
    except json.JSONDecodeError:
        return DEFAULT_FILES

def run_coder(user_request: str, plan: str, rag_context: list[dict]) -> dict:
    context = "\n\n".join([f"Source: {c.get('metadata',{}).get('source')}\n{c.get('text')}" for c in rag_context])
    prompt = f"""
Generate a small production-quality Python/FastAPI project.
Task: {user_request}
Plan: {plan}
RAG context: {context}
Return ONLY valid JSON with schema:
{{"files":[{{"path":"main.py","content":"..."}},{{"path":"tests/test_main.py","content":"..."}}]}}
"""
    return _extract_json(llm.complete(prompt, system="You are a senior coding agent. Return valid JSON only."))
