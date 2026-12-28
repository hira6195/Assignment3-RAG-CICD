
import pytest

import rag
from rag import answer, build_prompt, chunk_text, cosine, retrieve


def test_chunk_text():
    result = chunk_text("ABCDEFGHIJKL", 5, 2)
    assert result == ["ABCDE", "DEFGH", "GHIJK", "JKL"]


def test_empty_text():
    assert chunk_text("", 5, 2) == []


def test_chunk_size_one():
    assert chunk_text("ABC", 1, 0) == ["A", "B", "C"]


def test_invalid_size():
    with pytest.raises(ValueError):
        chunk_text("Hello", 0, 0)

    with pytest.raises(ValueError):
        chunk_text("abcdef", 4, 5)

    with pytest.raises(ValueError) as error:
        chunk_text("abcdef", 4, 4)

    assert str(error.value) == "Invalid size or overlap"

    with pytest.raises(ValueError):
        chunk_text("Hello", -1, -2)


def test_cosine():
    assert cosine([1, 0], [1, 0]) == 1.0
    assert cosine([1, 0], [0, 1]) == 0.0
    assert round(cosine([1, 0], [1, 1]), 5) == 0.70711


def test_cosine_zero_vector():
    assert cosine([0, 0], [1, 0]) == 0.0
    assert cosine([1, 0], [0, 0]) == 0.0


def fake_embed(text):
    return [1, 0]


def test_retrieve():
    index = [
        {"text": "Python", "source": "python.txt", "embedding": [1, 0]},
        {"text": "AI", "source": "ai.txt", "embedding": [0, 1]},
        {
            "text": "Programming",
            "source": "programming.txt",
            "embedding": [0.8, 0.2],
        },
    ]

    result = retrieve("Python", index, fake_embed, k=2, min_score=0.3)

    assert len(result) == 2
    assert result[0]["text"] == "Python"
    assert result[1]["text"] == "Programming"


def test_retrieve_default_k():
    index = [
        {"text": str(i), "source": f"{i}.txt", "embedding": [1, 0]}
        for i in range(5)
    ]

    result = retrieve("Python", index, fake_embed)

    assert len(result) == 3


def test_retrieve_threshold():
    index = [
        {"text": "Python", "source": "python.txt", "embedding": [1, 0]},
        {"text": "AI", "source": "ai.txt", "embedding": [0, 1]},
    ]

    result = retrieve("Python", index, fake_embed, min_score=0.9)

    assert len(result) == 1


def test_retrieve_ties():
    index = [
        {"text": "First", "source": "a.txt", "embedding": [1, 0]},
        {"text": "Second", "source": "b.txt", "embedding": [1, 0]},
    ]

    result = retrieve("Python", index, fake_embed, k=2)

    assert [item["text"] for item in result] == ["First", "Second"]


def test_build_prompt():
    hits = [
        {"source": "python.txt", "text": "Python is a programming language"},
        {"source": "ai.txt", "text": "AI means Artificial Intelligence"},
    ]

    prompt = build_prompt("What is Python?", hits)

    assert "What is Python?" in prompt
    assert "python.txt" in prompt
    assert "ai.txt" in prompt
    assert "Python is a programming language" in prompt
    assert "AI means Artificial Intelligence" in prompt
    assert "only using" in prompt
    assert "python.txt\nContent:" in prompt
    assert "XX" not in prompt


def fake_llm(prompt):
    return "Python is a programming language."


def test_answer():
    index = [
        {
            "text": "Python is a programming language",
            "source": "python.txt",
            "embedding": [1, 0],
        }
    ]

    result = answer("Python", index, fake_embed, fake_llm)

    assert result["answer"] == "Python is a programming language."
    assert result["sources"] == ["python.txt"]


def test_no_chunk_inside_previous():
    chunks = chunk_text("ABCDEF", 5, 2)

    assert chunks == ["ABCDE", "DEF"]
    assert not (chunks[1] in chunks[0])


def test_chunk_continues_after_duplicate():
    assert chunk_text("ABCDEF", 4, 2) == ["ABCD", "CDEF"]


def test_answer_without_results():
    result = answer("Python", [], fake_embed, fake_llm)

    assert result["answer"] == "I don't know"
    assert result["sources"] == []


def test_load_documents(tmp_path):
    (tmp_path / "test.txt").write_text(
        "Python is easy",
        encoding="utf-8",
    )

    result = rag.load_documents(tmp_path)

    assert result == [
        {"source": "test.txt", "text": "Python is easy"}
    ]


def test_create_chunks():
    documents = [{"source": "python.txt", "text": "ABCDEFGHIJ"}]

    result = rag.create_chunks(documents, size=5, overlap=2)

    assert result == [
        {"text": "ABCDE", "source": "python.txt"},
        {"text": "DEFGH", "source": "python.txt"},
        {"text": "GHIJ", "source": "python.txt"},
    ]


def test_embed_text(monkeypatch):
    class FakeVector:
        def tolist(self):
            return [0.1, 0.2]

    class FakeModel:
        def encode(self, text):
            return FakeVector()

    monkeypatch.setattr(rag, "model", FakeModel())

    assert rag.embed_text("Python") == [0.1, 0.2]


def test_create_index(monkeypatch):
    documents = [{"source": "python.txt", "text": "Python is easy"}]
    chunks = [{"source": "python.txt", "text": "Python is easy"}]

    monkeypatch.setattr(rag, "load_documents", lambda folder: documents)
    monkeypatch.setattr(rag, "create_chunks", lambda docs: chunks)
    monkeypatch.setattr(rag, "embed_text", lambda text: [0.1, 0.2])

    result = rag.create_index()

    assert result[0]["embedding"] == [0.1, 0.2]


def test_zero_overlap():
    assert chunk_text("ABC", 2, 0) == ["AB", "C"]


def test_retrieve_passes_query_to_embed():
    received = []

    def embed(text):
        received.append(text)
        return [1, 0]

    retrieve("Python programming", [], embed)

    assert received == ["Python programming"]


def test_retrieve_includes_exact_threshold(monkeypatch):
    monkeypatch.setattr(rag, "cosine", lambda a, b: 0.3)

    index = [
        {"text": "Python", "source": "python.txt", "embedding": [1, 0]}
    ]

    result = retrieve("Python", index, fake_embed, min_score=0.3)

    assert len(result) == 1


def test_answer_default_k():
    index = [
        {"text": str(i), "source": f"{i}.txt", "embedding": [1, 0]}
        for i in range(5)
    ]

    result = answer("Python", index, fake_embed, fake_llm)

    assert len(result["sources"]) == 3


def test_answer_passes_question_to_retrieve(monkeypatch):
    received = []

    def fake_retrieve(question, index, embed, k, min_score):
        received.append(question)
        return []

    monkeypatch.setattr(rag, "retrieve", fake_retrieve)

    answer("Python programming", [], fake_embed, fake_llm)

    assert received == ["Python programming"]


def test_answer_passes_question_to_build_prompt(monkeypatch):
    received = []

    monkeypatch.setattr(
        rag,
        "build_prompt",
        lambda q, h: received.append(q) or "Prompt",
    )

    answer(
        "Python programming",
        [{"text": "Python", "source": "python.txt", "embedding": [1, 0]}],
        lambda x: [1, 0],
        lambda p: "Answer",
    )

    assert received == ["Python programming"]


def test_answer_passes_prompt_to_llm(monkeypatch):
    received = []

    monkeypatch.setattr(
        rag,
        "build_prompt",
        lambda q, h: "Test prompt",
    )

    def fake_llm(prompt):
        received.append(prompt)
        return "Test answer"

    index = [
        {"text": "Python", "source": "python.txt", "embedding": [1, 0]}
    ]

    answer("Python", index, lambda x: [1, 0], fake_llm)

    assert received == ["Test prompt"]


def test_load_documents_default_folder(monkeypatch):
    received = []

    class FakePath:
        def __init__(self, folder):
            received.append(folder)

        def glob(self, pattern):
            return []

    monkeypatch.setattr(rag, "Path", FakePath)

    rag.load_documents()

    assert received == ["documents"]


def test_load_documents_uses_utf8(monkeypatch):
    received = []

    class FakeFile:
        name = "python.txt"

        def read_text(self, encoding):
            received.append(encoding)
            return "Python content"

    class FakePath:
        def __init__(self, folder):
            pass

        def glob(self, pattern):
            return [FakeFile()]

    monkeypatch.setattr(rag, "Path", FakePath)

    result = rag.load_documents()

    assert received == ["utf-8"]
    assert result == [
        {"source": "python.txt", "text": "Python content"}
    ]


def test_create_chunks_default_size(monkeypatch):
    received = []

    monkeypatch.setattr(
        rag,
        "chunk_text",
        lambda text, size, overlap: received.append((size, overlap))
        or ["chunk"],
    )

    rag.create_chunks([{"text": "Python", "source": "python.txt"}])

    assert received == [(500, 100)]


def test_embed_text_loads_correct_model(monkeypatch):
    import sys
    from types import ModuleType

    created = []
    encoded = []

    class FakeModel:
        def encode(self, text):
            encoded.append(text)

            class Result:
                def tolist(self):
                    return [0.5, 0.7]

            return Result()

    def fake_transformer(name):
        created.append(name)
        return FakeModel()

    fake_module = ModuleType("sentence_transformers")
    fake_module.SentenceTransformer = fake_transformer

    monkeypatch.setitem(
        sys.modules,
        "sentence_transformers",
        fake_module,
    )
    monkeypatch.setattr(rag, "model", None)

    assert rag.embed_text("Python") == [0.5, 0.7]
    assert created == ["all-MiniLM-L6-v2"]
    assert encoded == ["Python"]


def test_create_index_default_folder(monkeypatch):
    calls = []

    monkeypatch.setattr(
        rag,
        "load_documents",
        lambda folder: calls.append(folder) or [],
    )
    monkeypatch.setattr(rag, "create_chunks", lambda docs: [])

    assert rag.create_index() == []
    assert calls == ["documents"]


def test_create_index_passes_documents_to_chunks(monkeypatch):
    docs = [{"source": "test.txt", "text": "Python"}]
    received = []

    monkeypatch.setattr(rag, "load_documents", lambda folder: docs)
    monkeypatch.setattr(
        rag,
        "create_chunks",
        lambda documents: received.append(documents) or [],
    )

    assert rag.create_index("my_folder") == []
    assert received == [docs]


def test_create_index_embeds_chunk_text(monkeypatch):
    chunks = [{"text": "Python", "source": "test.txt"}]
    received = []

    monkeypatch.setattr(rag, "load_documents", lambda folder: [])
    monkeypatch.setattr(rag, "create_chunks", lambda docs: chunks)
    monkeypatch.setattr(
        rag,
        "embed_text",
        lambda text: received.append(text) or [0.5, 0.7],
    )

    result = rag.create_index()

    assert received == ["Python"]
    assert result[0]["embedding"] == [0.5, 0.7]


def test_chunk_text_negative_overlap():
    with pytest.raises(ValueError):
        chunk_text("Hello", 5, -1)
