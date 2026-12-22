FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && rm -rf /var/lib/apt/lists/*

COPY backend/requirements.txt backend/requirements.txt

RUN pip install --no-cache-dir -r backend/requirements.txt

COPY backend backend
COPY scripts scripts
COPY database database
COPY data/raw data/raw

RUN mkdir -p data/processed knowledge_base/vector_index reports

ENV PYTHONPATH=/app:/app/backend

EXPOSE 8000

CMD ["sh", "-c", "python -m scripts.setup_database && python -m scripts.build_knowledge_index && exec uvicorn backend.app.main:app --host 0.0.0.0 --port ${PORT:-8000} --workers 1"]