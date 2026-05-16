from pydantic import BaseModel, Field

class CodingRunRequest(BaseModel):
    request: str = Field(..., min_length=5)
    project_name: str = Field(default="demo_project", pattern=r"^[a-zA-Z0-9_\-]+$")
    use_rag: bool = True
    run_tests: bool = True

class EvaluationRequest(BaseModel):
    project_name: str
