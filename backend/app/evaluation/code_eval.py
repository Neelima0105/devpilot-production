from pathlib import Path
import json
from app.config import WORKSPACE

BENCHMARK = Path(__file__).with_name("benchmark_tasks.json")

def evaluate_project(project_name: str) -> dict:
    root = WORKSPACE / project_name
    files = [p for p in root.rglob("*") if p.is_file()] if root.exists() else []
    all_text = "\n".join([p.read_text(encoding="utf-8", errors="ignore") for p in files])
    tasks = json.loads(BENCHMARK.read_text(encoding="utf-8"))
    keyword_hits = {}
    for task in tasks:
        hits = [kw for kw in task["expected_keywords"] if kw.lower() in all_text.lower()]
        keyword_hits[task["id"]] = len(hits) / max(1, len(task["expected_keywords"]))
    file_score = 1.0 if files else 0.0
    keyword_score = sum(keyword_hits.values()) / max(1, len(keyword_hits))
    overall = round((file_score * 0.4) + (keyword_score * 0.6), 3)
    return {"project_name": project_name, "file_count": len(files), "keyword_hits": keyword_hits, "overall_code_eval": overall}

if __name__ == "__main__":
    print(evaluate_project("demo_project"))
