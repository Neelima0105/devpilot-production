import chromadb
from sentence_transformers import SentenceTransformer
from app.config import CHROMA_DIR, settings

class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=str(CHROMA_DIR))
        self.collection = self.client.get_or_create_collection("devpilot_knowledge")
        self.model = SentenceTransformer(settings.embedding_model)

    def upsert(self, docs: list[dict]):
        if not docs:
            return {"indexed": 0}
        embeddings = self.model.encode([d["text"] for d in docs]).tolist()
        self.collection.upsert(
            ids=[d["id"] for d in docs],
            documents=[d["text"] for d in docs],
            metadatas=[d.get("metadata", {}) for d in docs],
            embeddings=embeddings,
        )
        return {"indexed": len(docs)}

    def query(self, query: str, top_k: int = 5):
        embedding = self.model.encode([query]).tolist()[0]
        results = self.collection.query(query_embeddings=[embedding], n_results=top_k)
        out = []
        for i, doc in enumerate(results.get("documents", [[]])[0]):
            out.append({"text": doc, "metadata": results.get("metadatas", [[]])[0][i]})
        return out
