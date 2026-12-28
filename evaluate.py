import json
from src import rag

questions = json.load(open("evaluation_questions.json", encoding="utf-8"))
documents = rag.load_documents("documents")

settings = [(300, 50), (500, 100)]
results = []

for size, overlap in settings:
    chunks = rag.create_chunks(documents, size, overlap)

    for chunk in chunks:
        chunk["embedding"] = rag.embed_text(chunk["text"])

    hits = 0
    abstentions = 0

    print(f"\nChunk Size: {size}, Overlap: {overlap}")

    for item in questions:
        question = item["question"]

        retrieved = rag.retrieve(
            question, chunks, rag.embed_text, k=3
        )

        if item["answerable"]:
            found = any(
                hit["source"] == item["expected_source"]
                for hit in retrieved
            )
            hits += found
        else:
            response = rag.answer(
                question, chunks, rag.embed_text,
                lambda prompt: "LLM was called"
            )
            abstentions += response["answer"] == "I don't know"

    hit_rate = hits / 12 * 100
    abstention_rate = abstentions / 3 * 100

    print(f"Hit Rate@3: {hits}/12 = {hit_rate:.2f}%")
    print(f"Unanswerable abstentions: {abstentions}/3")
    print(f"Abstention Rate: {abstention_rate:.2f}%")

    results.append({
        "chunk_size": size,
        "overlap": overlap,
"total_chunks": len(chunks),
        "hit_rate_at_3": round(hit_rate, 2),
        "answerable_hits": hits,
        "unanswerable_abstentions": abstentions,
        "abstention_rate": round(abstention_rate, 2)
    })

with open("evaluation_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("\nResults saved in evaluation_results.json")
