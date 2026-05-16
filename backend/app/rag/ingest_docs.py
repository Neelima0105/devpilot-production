from pathlib import Path
from app.rag.chunker import chunk_text
from app.rag.vectorstore import VectorStore

KB_DIR = Path(__file__).resolve().parents[2] / "knowledge_base"

def index_knowledge_base() -> dict:
    store = VectorStore()
    docs = []
    for file in KB_DIR.glob("*.md"):
        text = file.read_text(encoding="utf-8")
        for i, chunk in enumerate(chunk_text(text)):
            docs.append({"id": f"{file.stem}_{i}", "text": chunk, "metadata": {"source": file.name, "chunk": i}})
    return store.upsert(docs)

if __name__ == "__main__":
    print(index_knowledge_base())
