import json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas.request_models import CodingRunRequest, EvaluationRequest
from app.workflows.coding_workflow import CodingWorkflow
from app.config import WORKSPACE
from app.evaluation.code_eval import evaluate_project

app = FastAPI(title="DevPilot Production", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
RUNS_DIR = WORKSPACE / "_runs"
RUNS_DIR.mkdir(parents=True, exist_ok=True)

@app.get("/health")
def health():
    return {"status": "ok", "service": "devpilot-production"}

@app.post("/runs")
def create_run(req: CodingRunRequest):
    result = CodingWorkflow().run(req.request, req.project_name, req.use_rag, req.run_tests)
    (RUNS_DIR / f"{result['run_id']}.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result

@app.get("/runs/{run_id}")
def get_run(run_id: str):
    path = RUNS_DIR / f"{run_id}.json"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Run not found")
    return json.loads(path.read_text(encoding="utf-8"))

@app.get("/projects/{project_name}/files")
def list_project_files(project_name: str):
    root = WORKSPACE / project_name
    if not root.exists():
        raise HTTPException(status_code=404, detail="Project not found")
    return {"files": [str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()]}

@app.post("/evaluate/code")
def evaluate_code(req: EvaluationRequest):
    return evaluate_project(req.project_name)

@app.post("/evaluate/ragas")
def evaluate_ragas():
    from app.evaluation.ragas_eval import run_ragas_evaluation
    return run_ragas_evaluation()
