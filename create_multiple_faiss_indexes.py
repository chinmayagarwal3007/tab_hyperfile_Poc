import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
from docx import Document

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def read_docx(file_path):
    """Read text content from a .docx file"""
    doc = Document(file_path)
    text = "\n".join([p.text.strip() for p in doc.paragraphs if p.text.strip()])
    return text


def chunk_table_columns(text):
    """Split into chunks per column definition"""
    chunks = []
    current_chunk = []
    for line in text.splitlines():
        if line.startswith("Schema_name:"):
            if current_chunk:
                chunks.append("\n".join(current_chunk).strip())
                current_chunk = []
        current_chunk.append(line)
    if current_chunk:
        chunks.append("\n".join(current_chunk).strip())
    print(chunks)
    return chunks


def chunk_relations(text):
    """Split into chunks per relationship"""
    chunks = []
    current_chunk = []
    for line in text.splitlines():
        if line.startswith("Table_relationship:"):
            if current_chunk:
                chunks.append("\n".join(current_chunk).strip())
                current_chunk = []
        current_chunk.append(line)
    if current_chunk:
        chunks.append("\n".join(current_chunk).strip())
    return chunks


def chunk_kpis(text):
    """Split into chunks per KPI"""
    chunks = []
    current_chunk = []
    for line in text.splitlines():
        if line.startswith("KPI_name:"):
            if current_chunk:
                chunks.append("\n".join(current_chunk).strip())
                current_chunk = []
        current_chunk.append(line)
    if current_chunk:
        chunks.append("\n".join(current_chunk).strip())
    return chunks


def create_faiss_index(chunks, index_name):
    """Embed text chunks and save FAISS index + metadata"""
    if not chunks:
        print(f"⚠️ No chunks found for {index_name}")
        return
    embeddings = model.encode(chunks, convert_to_numpy=True)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    # Save index and metadata
    faiss.write_index(index, f"{index_name}.faiss")
    with open(f"{index_name}.pkl", "wb") as f:
        pickle.dump(chunks, f)
    print(f"✅ Created {index_name}.faiss with {len(chunks)} chunks.")


# === Paths to your files ===
brand_TABLE_COL_FILE = "brand_table.docx"
calendar_TABLE_COL_FILE = "calendar_table.docx"
order_TABLE_COL_FILE = "order_table.docx"
sales_TABLE_COL_FILE = "sales_table.docx"
# TABLE_REL_FILE = "tables_relation.docx"
# KPI_FILE = "KPI_definition.docx"

# === Read and process ===
brand_table_text = read_docx(brand_TABLE_COL_FILE)
calendar_table_text = read_docx(calendar_TABLE_COL_FILE)
order_table_text = read_docx(order_TABLE_COL_FILE)
sales_table_text = read_docx(sales_TABLE_COL_FILE)
# relation_text = read_docx(TABLE_REL_FILE)
# kpi_text = read_docx(KPI_FILE)

brand_table_chunks = chunk_table_columns(brand_table_text)
calendar_table_chunks = chunk_table_columns(calendar_table_text)
order_table_chunks = chunk_table_columns(order_table_text)
sales_table_chunks = chunk_table_columns(sales_table_text)
# relation_chunks = chunk_relations(relation_text)
# kpi_chunks = chunk_kpis(kpi_text)

# === Create separate indexes ===
create_faiss_index(brand_table_chunks, "brand_table_columns_index")
create_faiss_index(calendar_table_chunks, "calendar_table_columns_index")
create_faiss_index(order_table_chunks, "order_table_columns_index")
create_faiss_index(sales_table_chunks, "sales_table_columns_index")
# create_faiss_index(relation_chunks, "table_relations_index")
# create_faiss_index(kpi_chunks, "kpi_index")
