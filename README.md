<div align="center">

# RAG Chatbot

**Ask questions about your PDFs — powered by retrieval-augmented generation.**

Upload a document, embed its contents into a vector index, and get grounded answers from an LLM using only what’s in the file.

<br />

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![FAISS](https://img.shields.io/badge/FAISS-Vector%20Search-00599C?style=for-the-badge&logo=meta&logoColor=white)](https://github.com/facebookresearch/faiss)
[![Groq](https://img.shields.io/badge/Groq-Llama%203.3-F55036?style=for-the-badge)](https://groq.com/)

[Features](#-features) · [How It Works](#-how-it-works) · [Quick Start](#-quick-start) · [API Reference](#-api-reference)

</div>

---

## ✨ Features

| | |
|---|---|
| **PDF ingestion** | Extract text from PDFs with PyMuPDF and split into searchable chunks |
| **Semantic search** | Embed chunks with `all-MiniLM-L6-v2` and retrieve the top matches via FAISS |
| **Grounded answers** | Generate responses with Groq’s Llama 3.3 — constrained to retrieved context |
| **Simple REST API** | Two endpoints: upload a PDF, then ask questions |
| **Interactive docs** | Auto-generated Swagger UI at `/docs` |

---

## 🧠 How It Works

```mermaid
flowchart LR
    A[📄 PDF Upload] --> B[Extract & Chunk Text]
    B --> C[Sentence Transformers]
    C --> D[(FAISS Index)]
    E[❓ Question] --> F[Query Embedding]
    F --> D
    D --> G[Top-k Chunks]
    G --> H[Groq LLM]
    H --> I[💬 Answer]
```

1. **Upload** — A PDF is parsed, cleaned, and split into ~300-word chunks.
2. **Index** — Each chunk is embedded and stored in a FAISS L2 index.
3. **Retrieve** — Your question is embedded; the 5 nearest chunks are fetched.
4. **Generate** — Llama 3.3 answers using only those chunks as context.

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|------------|
| **API** | [FastAPI](https://fastapi.tiangolo.com/) + [Uvicorn](https://www.uvicorn.org/) |
| **PDF parsing** | [PyMuPDF](https://pymupdf.readthedocs.io/) |
| **Embeddings** | [sentence-transformers](https://www.sbert.net/) (`all-MiniLM-L6-v2`) |
| **Vector store** | [FAISS](https://github.com/facebookresearch/faiss) (in-memory) |
| **LLM** | [Groq](https://groq.com/) — `llama-3.3-70b-versatile` |

---

## 📁 Project Structure

```
rag-chatbot/
└─ backend/
   ├── main.py                 # FastAPI app entry point
   ├── requirements.txt        # Python dependencies
   ├── routes/
   │   └── rag_routes.py       # /upload-pdf and /ask endpoints
   ├── services/
   │   ├── pdf_services.py     # PDF extraction & chunking
   │   ├── embedding_services.py  # Embeddings & retrieval
   │   └── llm_services.py     # Groq LLM integration
   └── utils/
       └── state.py            # Shared in-memory state
```

---

## 🚀 Quick Start

### Prerequisites

- Python **3.10+**
- A [Groq API key](https://console.groq.com/)

### 1. Clone & install

```bash
git clone https://github.com/your-username/rag-chatbot.git
cd rag-chatbot/backend

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

> **Note:** The first run downloads the embedding model (~90 MB). Allow a minute on a fresh install.

### 2. Configure environment

Create `backend/.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 3. Run the server

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open **http://localhost:8000/docs** for the interactive API explorer.

---

## 📡 API Reference

### `GET /health`

Health check.

```bash
curl http://localhost:8000/health
```

```json
{ "status": "ok" }
```

---

### `POST /upload-pdf`

Upload a PDF to index. Replaces any previously uploaded document.

```bash
curl -X POST http://localhost:8000/upload-pdf \
  -F "file=@/path/to/document.pdf"
```

**Response**

```json
{
  "message": "PDF uploaded",
  "chunks": 42
}
```

---

### `POST /ask`

Ask a question about the uploaded PDF.

```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the main topic of this document?"}'
```

**Response**

```json
{
  "question": "What is the main topic of this document?",
  "retrieved_chunks": ["...", "..."],
  "answer": "The document discusses..."
}
```

If no PDF has been uploaded yet:

```json
{ "error": "Upload PDF first" }
```

---

## ⚙️ Configuration

| Variable | Required | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | Yes | API key from [Groq Console](https://console.groq.com/) |

Default tuning (in code):

| Setting | Value | Location |
|---------|-------|----------|
| Chunk size | 300 words | `pdf_services.py` |
| Top-k retrieval | 5 chunks | `embedding_services.py` |
| Embedding model | `all-MiniLM-L6-v2` | `embedding_services.py` |
| LLM model | `llama-3.3-70b-versatile` | `llm_services.py` |

---

## 💡 Example Workflow

```bash
# 1. Start the server
uvicorn main:app --reload

# 2. Upload a PDF
curl -X POST http://localhost:8000/upload-pdf -F "file=@report.pdf"

# 3. Ask questions
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Summarize the key findings in three bullet points."}'
```

---

## ⚠️ Limitations

- **In-memory storage** — Uploads are lost when the server restarts.
- **Single document** — Each new upload replaces the previous index.
- **Text-based PDFs** — Scanned/image-only PDFs without OCR are not supported.

---

## 📄 License

This project is open source. Use and modify it freely.

---

<div align="center">

Built with FastAPI, FAISS, and Groq

</div>
