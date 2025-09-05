
FROM python:3.10-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt ./
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY . .

# Expose FastAPI
EXPOSE 8000

# Expect OLLAMA_BASE_URL env pointing to host (e.g., http://host.docker.internal:11434)
ENV OLLAMA_BASE_URL=http://host.docker.internal:11434
ENV LLM_MODEL=mistral
ENV EMBED_MODEL=nomic-embed-text
ENV USE_OLLAMA_EMBEDDINGS=1
ENV CHROMA_DIR=./chroma

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
