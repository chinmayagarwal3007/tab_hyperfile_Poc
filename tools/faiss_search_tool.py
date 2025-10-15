# tools/faiss_search_tool.py
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

class FaissSearchTool:
    def __init__(self, index_file, metadata_file):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = faiss.read_index(index_file)
        with open(metadata_file, "rb") as f:
            self.chunks = pickle.load(f)

    def search(self, query, top_k=10):
        vec = self.model.encode([query])
        distances, indices = self.index.search(np.array(vec), top_k)
        results = [self.chunks[idx] for idx in indices[0]]
        return results
