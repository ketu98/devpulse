# Designing Efficient Document Ingestion Pipelines for AI Systems

Document ingestion includes parsing, chunking, provenance and indexing. The self-contained POC ingests a temporary UTF-8 text file and produces overlapping word chunks with source and offsets. It does not parse PDFs or DOCX files, run OCR or build embeddings; add format-specific parsers and token-aware sizing when needed.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
