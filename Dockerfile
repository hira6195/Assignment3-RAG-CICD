FROM python:3.11-slim

RUN addgroup --system app && adduser --system --ingroup app app

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY src/ ./src/
COPY documents/ ./documents/
COPY smoke_test.py ./

USER app

CMD ["python", "smoke_test.py"]