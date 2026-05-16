from app.llm_client import llm

def run_reviewer(files: list[dict]) -> dict:
    joined = "\n\n".join([f"FILE: {f['path']}\n{f['content'][:3000]}" for f in files])
    prompt = f"Review code for correctness, maintainability, imports, and production readiness.\n{joined}"
    review = llm.complete(prompt, system="You are a strict code reviewer.")
    score = 0.85 if "missing" not in review.lower() else 0.65
    return {"review": review, "score": score}
