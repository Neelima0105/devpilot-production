import os
from openai import OpenAI
from app.config import settings

class LLMClient:
    def __init__(self):
        self.api_key = settings.openai_api_key or os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=self.api_key) if self.api_key else None

    def complete(self, prompt: str, system: str = "You are a helpful senior software engineer.") -> str:
        if not self.client:
            return self._offline_fallback(prompt)
        response = self.client.responses.create(
            model=settings.llm_model,
            input=[{"role": "system", "content": system}, {"role": "user", "content": prompt}],
        )
        return response.output_text

    def _offline_fallback(self, prompt: str) -> str:
        if "json" in prompt.lower() and "files" in prompt.lower():
            return '''{
  "files": [
    {"path": "main.py", "content": "from fastapi import FastAPI\\n\\napp = FastAPI()\\n\\n@app.get('/health')\\ndef health():\\n    return {'status': 'ok'}\\n"},
    {"path": "tests/test_main.py", "content": "from fastapi.testclient import TestClient\\nfrom main import app\\n\\nclient = TestClient(app)\\n\\ndef test_health():\\n    response = client.get('/health')\\n    assert response.status_code == 200\\n    assert response.json()['status'] == 'ok'\\n"},
    {"path": "requirements.txt", "content": "fastapi\\nuvicorn\\npytest\\nhttpx\\n"}
  ]
}'''
        return "Offline fallback: production plan created with API, tests, security, and deployment notes."

llm = LLMClient()
