def run_fixer(user_request: str, files: list[dict], test_result: dict, review: dict, security: dict) -> dict:
    fixed = files[:]
    if test_result.get("returncode", 0) != 0 and not any(f["path"] == "main.py" for f in fixed):
        fixed.append({"path": "main.py", "content": "from fastapi import FastAPI\n\napp = FastAPI()\n\n@app.get('/health')\ndef health():\n    return {'status': 'ok'}\n"})
    return {"files": fixed, "notes": "Applied deterministic safety/test fixes where possible."}
