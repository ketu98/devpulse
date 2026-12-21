<!-- Generated draft: not yet verified. Review and run before publication. -->

## What this demonstrates

This POC demonstrates a hybrid search strategy for Retrieval-Augmented Generation (RAG), combining vector and keyword database retrieval to improve result relevance and diversity.

## How it works

The `HybridSearch` class fetches results from both a simulated vector DB (with scored matches) and a keyword DB (with exact matches). It runs both searches concurrently using `asyncio` and `ThreadPoolExecutor`, merges results, sorts by score, and returns top 3 results. A validation function ensures minimal output quality.

## How to run

```bash
python hybrid_search.py
```

## Things to try

- Increase `max_concurrent` to observe performance trade-offs.
- Modify query to test edge cases (e.g., "AI" vs. "machine learning").
- Adjust result limit (e.g., to 5) to evaluate diversity.

## SDK and Dependencies

- `python-dotenv` (not used)
- `asyncio`, `threading`, `dataclasses`, `random`, `logging`

**Review blocker**: No environment variables are used, but `python-dotenv` is listed in requirements. This is a mismatch—remove or clarify.  
**Review blocker**: `ThreadPool_Executor` has a typo (should be `ThreadPoolExecutor`). This is a critical error in code and must be corrected before execution.
