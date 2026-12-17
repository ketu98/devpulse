# Building a RAG System with FastAPI: A Practical Guide

Retrieval-augmented generation supplies retrieved context to a generator. This FastAPI POC uses keyword overlap and an extractive mock generator, includes source IDs and abstains with no evidence. It does not use Chroma, an embedding model or a real LLM. Production needs permissions-aware retrieval, evaluated relevance, and independent source checking.

## Run

From this directory, with Python 3.12:

```bash
python -m pip install -r requirements.txt
python main.py
# Optional HTTP server: python -m uvicorn main:app
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
