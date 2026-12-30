FROM python:3.11-slim

RUN addgroup --system app && adduser --system --ingroup app app

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY --chown=app:app src/ ./src/
COPY --chown=app:app documents/ ./documents/
COPY --chown=app:app smoke_test.py ./

USER app

CMD ["python", "smoke_test.py"]