FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY src/ ./src/
COPY documents/ ./documents/
COPY smoke_test.py ./

CMD ["python", "smoke_test.py"]