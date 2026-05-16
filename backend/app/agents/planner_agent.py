from app.llm_client import llm

def run_planner(user_request: str) -> str:
    prompt = f"Create a production-ready implementation plan. Task: {user_request}. Return files, functions/classes, tests, security notes, deployment notes."
    return llm.complete(prompt, system="You are a senior software architect and planning agent.")
