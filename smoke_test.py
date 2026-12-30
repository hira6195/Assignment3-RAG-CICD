from src import rag

# Check document loading
documents = rag.load_documents("documents")
assert documents, "No documents found"

# Check known information in Python document
python_doc = next(
    (doc for doc in documents if doc["source"] == "python.txt"),
    None
)
assert python_doc is not None
assert "Python is a high-level, interpreted programming language" in python_doc["text"]

# Check text chunking
chunks = rag.create_chunks(documents, size=300, overlap=50)
assert chunks, "Chunk creation failed"

# Check retrieval with a test embedding
index = [{
    "source": "python.txt",
    "text": "Python is a high-level, interpreted programming language.",
    "embedding": [1.0, 0.0]
}]

hits = rag.retrieve(
    "What is Python?",
    index,
    lambda query: [1.0, 0.0],
    k=1
)

assert hits, "Retrieval failed"
assert hits[0]["text"] == index[0]["text"]

print("Smoke test passed: RAG document loading, chunking and retrieval.")
print("Known answer: Python is a high-level, interpreted programming language.")