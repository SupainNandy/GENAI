from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Single query embedding
text = "Delhi is the capital of India"
vector = embedding.embed_query(text)
print(f"Query vector length: {len(vector)}")
print(f"First 5 values: {vector[:5]}")

# Multiple documents embedding
documents = [
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Paris is the capital of France",
]
doc_vectors = embedding.embed_documents(documents)
print(f"Embedded {len(doc_vectors)} documents (dim={len(doc_vectors[0])})")
