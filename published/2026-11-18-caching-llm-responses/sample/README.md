# Caching LLM Responses for Improved Performance and Efficiency

Exact-response caching reduces repeated generation calls when caching is appropriate. The sample includes tenant and model identity, prompt, generation parameters and TTL in its behavior, and counts mock calls instead of claiming latency gains. An actual key must cover system instructions, retrieval corpus, model version and all relevant settings. Avoid caching sensitive or personalized outputs across authorization boundaries.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
