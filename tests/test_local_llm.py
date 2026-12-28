

import sys

import local_llm


def test_llm(monkeypatch):
    calls = []

    def fake_pipeline(*args, **kwargs):
        calls.append((args, kwargs))

        assert args == ("text2text-generation",)
        assert kwargs == {
            "model": "google/flan-t5-small",
            "device": -1
        }

        def fake_model(prompt, **options):
            assert prompt in ["What is Python?", "Another question"]
            assert options == {
                "max_new_tokens": 150,
                "num_beams": 4,
                "no_repeat_ngram_size": 3,
                "repetition_penalty": 2.0,
                "do_sample": False
            }
            return [{"generated_text": "Python is a programming language."}]

        return fake_model

    class FakeTransformers:
        pipeline = staticmethod(fake_pipeline)

    monkeypatch.setitem(sys.modules, "transformers", FakeTransformers)
    local_llm.model = None

    result = local_llm.llm("What is Python?")

    assert result == "Python is a programming language."
    assert len(calls) == 1
    assert local_llm.llm("Another question") == "Python is a programming language."
    assert len(calls) == 1

