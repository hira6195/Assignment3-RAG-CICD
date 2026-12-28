

model = None

def llm(prompt):
    global model

    if model is None:
        from transformers import pipeline
        model = pipeline(
            "text2text-generation",
            model="google/flan-t5-small",
            device=-1
        )

    result = model(
        prompt,
        max_new_tokens=150,
        num_beams=4,
        no_repeat_ngram_size=3,
        repetition_penalty=2.0,
        do_sample=False
    )
    return result[0]["generated_text"]
