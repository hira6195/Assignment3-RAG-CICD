
import math
from pathlib import Path


def chunk_text(text: str, size: int, overlap: int) -> list[str]:
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("Invalid size or overlap")

    chunks = []
    for i in range(0, len(text), size - overlap):
        chunk = text[i:i + size]
        if chunks and chunk in chunks[-1]:
            continue
        chunks.append(chunk)

    return chunks


def cosine(a: list[float], b: list[float]) -> float:
    if not any(a) or not any(b):
        return 0.0

    return sum(x * y for x, y in zip(a, b)) / (
        math.sqrt(sum(x * x for x in a)) *
        math.sqrt(sum(y * y for y in b))
    )


def retrieve(query, index, embed, k=3, min_score=0.3):
    query_vector = embed(query)
    hits = []

    for position, item in enumerate(index):
        score = cosine(query_vector, item["embedding"])

        if score >= min_score:
            hits.append((score, position, item))

    hits.sort(key=lambda x: -x[0])
    return [item for score, position, item in hits[:k]]


def build_prompt(question: str, hits: list) -> str:
    context = "\n".join(
        f"Source: {hit['source']}\nContent: {hit['text']}"
        for hit in hits
    )

    return f"""Give a short factual answer to the question.
Answer only using the relevant information from the context.
Do not include unrelated information.
If the answer is missing, say I don't know.

Question: {question}

Context:
{context}

Answer:
"""


def answer(question, index, embed, llm, k=3, min_score=0.3):
    hits = retrieve(question, index, embed, k, min_score)

    if not hits:
        return {"answer": "I don't know", "sources": []}

    prompt = build_prompt(question, hits)

    return {
        "answer": llm(prompt),
        "sources": list(dict.fromkeys(hit["source"] for hit in hits))
    }


def load_documents(folder="documents"):
    documents = []

    for file in Path(folder).glob("*.txt"):
        text = file.read_text(encoding="utf-8")
        documents.append({"source": file.name, "text": text})

    return documents


def create_chunks(documents, size=500, overlap=100):
    chunks = []

    for doc in documents:
        for chunk in chunk_text(doc["text"], size, overlap):
            chunks.append({
                "text": chunk,
                "source": doc["source"]
            })

    return chunks


model = None


def embed_text(text):
    global model

    if model is None:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer("all-MiniLM-L6-v2")

    return model.encode(text).tolist()


def create_index(folder="documents"):
    documents = load_documents(folder)
    chunks = create_chunks(documents)

    for chunk in chunks:
        chunk["embedding"] = embed_text(chunk["text"])

    return chunks
