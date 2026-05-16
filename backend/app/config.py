from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    llm_model: str = Field(default="gpt-4o-mini", alias="LLM_MODEL")
    embedding_model: str = Field(default="all-MiniLM-L6-v2", alias="EMBEDDING_MODEL")
    workspace_root: str = Field(default="generated_projects", alias="WORKSPACE_ROOT")
    max_fix_attempts: int = Field(default=2, alias="MAX_FIX_ATTEMPTS")
    class Config:
        env_file = ".env"
        populate_by_name = True

settings = Settings()
BASE_DIR = Path(__file__).resolve().parents[1]
WORKSPACE = (BASE_DIR / settings.workspace_root).resolve()
WORKSPACE.mkdir(exist_ok=True, parents=True)
CHROMA_DIR = (BASE_DIR / "chroma_db").resolve()
