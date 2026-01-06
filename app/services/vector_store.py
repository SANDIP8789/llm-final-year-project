import faiss
import numpy as np

class FaissVectorStore:
    def __init__(self, embedding_dim):
        self.index = faiss.IndexFlatL2(embedding_dim)
        self.text_chunks = []

    def add_embeddings(self, embeddings, chunks):
        vectors = np.array(embeddings).astype("float32")
        self.index.add(vectors)
        self.text_chunks.extend(chunks)

    def similarity_search(self, query_embedding, top_k=3):
        query = np.array([query_embedding]).astype("float32")
        _, indices = self.index.search(query, top_k)
        return [self.text_chunks[i] for i in indices[0] if i < len(self.text_chunks)]
