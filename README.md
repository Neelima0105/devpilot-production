# DevPilot Production: Multi-Agent RAG MCP Coding Assistant

Production-style portfolio project combining multi-agent workflow orchestration, RAG over coding standards, real MCP tools using `@mcp.tool`, safe sandboxed file execution, pytest automation, auto-fix loop, security review, FastAPI, React dashboard, Docker, CI, and evaluation hooks.

## Architecture

```text
User Request -> FastAPI /runs -> Planner -> RAG Agent -> Coder -> Test Agent
-> MCP Tool Client -> MCP Tool Server (@mcp.tool) -> Pytest -> Reviewer
-> Security Agent -> Fixer Retry Loop -> Final output + files + score
```

## Quick Start

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env .env
python -m app.rag.ingest_docs
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

## Real MCP

Real MCP tools are in `backend/app/mcp_server/server.py` and use `@mcp.tool()`:

- `write_file`
- `read_file`
- `list_files`
- `run_pytest`

The API uses a local adapter by default so the repo runs easily, while the real MCP server is included for production-style architecture and can be wired through stdio.

## Evaluation

- Code evaluation: file generation, keyword match, and score.
- RAGAS hook: faithfulness, answer relevancy, context precision, and context recall.

## Resume Bullet

Built DevPilot, a production-style multi-agent coding assistant using FastAPI, RAG, real MCP tools, OpenAI LLMs, safe tool execution, pytest automation, security review, auto-fix loops, Docker, CI, and RAGAS evaluation hooks.
