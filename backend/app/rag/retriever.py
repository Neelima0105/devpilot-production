from app.rag.vectorstore import VectorStore

class RAGRetriever:
    def __init__(self):
        self.store = VectorStore()
    def retrieve(self, query: str, top_k: int = 5) -> list[dict]:
        return self.store.query(query, top_k=top_k)
