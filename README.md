
# AI CRM Generator

A fully free, local GenAI workflow to generate **domain-specific CRM codebases** (FastAPI + SQLAlchemy) for:
- Real Estate
- Healthcare
- E-commerce
- Education
- Freelancers

## Tech Stack
- **Model (free):** Mistral 7B via **Ollama**
- **RAG:** LangChain + **ChromaDB**
- **Embeddings (free):** `nomic-embed-text` via Ollama (or `sentence-transformers/all-MiniLM-L6-v2`)
- **API:** FastAPI
- **Orchestration:** LangChain
- **Container:** Docker (connects to host Ollama)

---

## Prerequisites
1. **Python 3.10+** and **Git**
2. **Ollama** installed
3. Pull free models:
   ```bash
   ollama pull mistral
   ollama pull nomic-embed-text
   ```

> Ollama runs a local server at `http://localhost:11434` by default.

---

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env`:
```
OLLAMA_BASE_URL=http://localhost:11434
LLM_MODEL=mistral
EMBED_MODEL=nomic-embed-text
CHROMA_DIR=./chroma
```

---

## 1) Run the API
```bash
uvicorn app.main:app --reload --port 8000
```

### Generate CRM (example: Freelancers)
```bash
curl -X POST "http://127.0.0.1:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "domain": "freelancers",
    "entities": ["Clients","Projects","Invoices","TimeEntries"],
    "features": ["CRUD","Search","Pagination"]
  }'
```

### Chatbot
```bash
curl -X POST "http://127.0.0.1:8000/chat" -H "Content-Type: application/json" -d '{
  "message": "Create a project for client 1 named AI CRM"
}
```

Outputs are saved under `outputs/<domain>/` as real files parsed from the model’s response.

---

## 2) Docker (API)
> This container expects **Ollama running on the host**. Pass the base URL via env.

```bash
docker build -t ai-crm-gen .
docker run --rm -p 8000:8000 \
  -e OLLAMA_BASE_URL=http://host.docker.internal:11434 \
  -e LLM_MODEL=mistral \
  -e EMBED_MODEL=nomic-embed-text \
  ai-crm-gen
```

---

## Repository Layout
```
ai-crm-gen/
├─ app/
│  ├─ main.py               # FastAPI app
│  ├─ chains.py             # LLM + RAG + prompt
│  ├─ ingest.py             # Build Chroma from /kb docs
│  ├─ utils.py              # Save parsed files from LLM output
│  ├─ settings.py           # Env & constants
│  ├─ kb/                   # Domain notes (RAG source)
│  │   ├─ real_estate.md
│  │   ├─ healthcare.md
│  │   ├─ ecommerce.md
│  │   ├─ education.md
│  │   └─ freelancers.md
│  └─ prompts/
│      └─ system.md         # Authoritative system prompt
├─ outputs/                 # Generated codebases (per domain)
│  └─ .gitkeep
├─ requirements.txt
├─ Dockerfile
└─ .env
```
