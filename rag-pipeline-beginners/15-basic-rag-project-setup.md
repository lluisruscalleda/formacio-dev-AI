# Step 15. Basic RAG Project Setup

## Project structure

```
rag-project/
├── data/              # PDF files (your documents)
├── ingest.py          # load, chunk, create embeddings
├── ask.py             # retrieve and generate answers
├── vector_store/      # FAISS index and related files
├── .env               # API keys and configuration
└── requirements.txt   # Python dependencies
```

## Install

```bash
pip install sentence-transformers faiss-cpu pypdf
```

## Main tools

- **PyPDF:** Used for reading PDF files.
- **sentence-transformers:** Used for creating text embeddings.
- **FAISS:** Used for performing local similarity searches over the embeddings.
- **Any chosen LLM API or local model:** Used for generating the final response.

## Safe setup

- Keep API keys secure in a `.env` file.
- Never commit secrets (like API keys) to version control.
- Start the project with 2–3 small, trusted PDFs to test the pipeline's functionality.

## Basic workflow

```
data (PDF files) → ingest.py (load, chunk, create embeddings) → FAISS index + chunks → ask.py (retrieve similar chunks and prompt) → answer (generated response)
```

## Important note

Library APIs can change; it is more important to understand the overall pipeline architecture than to memorize specific import statements.

## Key takeaway

First build a small local pipeline, then add scale and features.

---

[← Prev](14-prompting-the-llm-with-context.md) | [Index](index.md) | [Next →](16-build-the-indexing-pipeline.md)
