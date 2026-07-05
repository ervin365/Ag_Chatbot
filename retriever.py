import faiss
import numpy as np

class Retriever:
    def __init__(self, dimension):
        self.index = faiss.IndexFlatL2(dimension)
        self.text_chunks = []

    def build_index(self, embeddings, chunks):
        self.index.add(embeddings)
        self.text_chunks = chunks

    def search(self, query_embedding, k=3):
        distances, indices = self.index.search(query_embedding, k)
        results = [self.text_chunks[i] for i in indices[0]]
        return results