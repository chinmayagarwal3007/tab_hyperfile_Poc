import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def search_index(index_file, metadata_file, query, top_k=3):
    # Load FAISS index
    index = faiss.read_index(index_file)
    
    # Load chunk metadata
    with open(metadata_file, "rb") as f:
        chunks = pickle.load(f)
    
    # Embed query
    query_vec = model.encode([query])
    
    # Search
    distances, indices = index.search(np.array(query_vec), top_k)
    
    print(f"\n🔍 Query: {query}\nTop {top_k} results from {index_file}:")
    for i, idx in enumerate(indices[0]):
        print(f"\n{i+1}. Score: {distances[0][i]:.4f}\n{chunks[idx]}\n")


if __name__ == "__main__":
    # Example queries
    search_index("table_columns_index.faiss", "table_columns_index.pkl",
                 "what is the foreign key in orders table?")
    
    search_index("table_relations_index.faiss", "table_relations_index.pkl",
                 "how is brand_profile connected to sales?")
    
    search_index("kpi_index.faiss", "kpi_index.pkl",
                 "how do I calculate the total order value?")
