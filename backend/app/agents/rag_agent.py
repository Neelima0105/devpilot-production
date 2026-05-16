from app.rag.retriever import RAGRetriever

def run_rag_agent(user_request: str) -> list[dict]:
    return RAGRetriever().retrieve(user_request, top_k=5)
