import os
import json
import numpy as np

class RAGEngine:
    def __init__(self, vector_dir="Project 5/data/vector_db"):
        self.vector_dir = vector_dir
        os.makedirs(self.vector_dir, exist_ok=True)
        self.documents = []
        self.seed_knowledge_base()

    def seed_knowledge_base(self):
        # Default enterprise knowledge base chunks
        self.documents = [
            {
                "doc_id": "policy_01",
                "title": "Corporate Discount Policy",
                "content": "Discounts exceeding 20% on Furniture items (especially Tables) require Regional Sales Manager approval. Steep discounting on Tables has resulted in negative profit margins (-5.1% margin)."
            },
            {
                "doc_id": "strategy_02",
                "title": "Technology Revenue Driver Strategy",
                "content": "Technology category (Copiers, Phones, Accessories) maintains an industry-leading 28.4% profit margin. Executive strategy calls for bundling high-margin Copiers with office furniture setups."
            },
            {
                "doc_id": "regional_03",
                "title": "Regional Fulfillment Network",
                "content": "West Region (California, Washington) generates 35% of net profit. South Region underperforms due to high third-party freight costs. Establishing an Atlanta hub is recommended."
            },
            {
                "doc_id": "customer_04",
                "title": "Customer Segment LTV Policy",
                "content": "Corporate and Home Office segments demonstrate 2.5x higher Average Order Value (AOV) than individual Consumer segments ($1,620 AOV vs $850 AOV)."
            }
        ]
        self.save_vector_index()

    def save_vector_index(self):
        index_path = os.path.join(self.vector_dir, "document_index.json")
        with open(index_path, "w") as f:
            json.dump(self.documents, f, indent=4)

    def add_document(self, title, content):
        doc_id = f"doc_{len(self.documents) + 1}"
        new_doc = {"doc_id": doc_id, "title": title, "content": content}
        self.documents.append(new_doc)
        self.save_vector_index()
        print(f"[RAG] Document '{title}' indexed into vector storage.")

    def search_similar_chunks(self, query: str, top_k: int = 2) -> list:
        query_words = set(query.lower().split())
        results = []

        for doc in self.documents:
            content_words = set(doc["content"].lower().split())
            intersection = query_words.intersection(content_words)
            score = len(intersection) / max(1, len(query_words))
            results.append({"doc": doc, "similarity_score": round(score, 4)})

        # Sort by similarity score
        results.sort(key=lambda x: x["similarity_score"], reverse=True)
        return [r["doc"] for r in results[:top_k]]

rag_engine = RAGEngine()

if __name__ == "__main__":
    chunks = rag_engine.search_similar_chunks("discount policy on tables")
    print(f"RAG Search Found {len(chunks)} relevant chunks:")
    for c in chunks:
        print(f"  • [{c['title']}]: {c['content'][:80]}...")
