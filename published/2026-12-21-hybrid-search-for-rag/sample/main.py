# Optimizing Retrieval-Augmented Generation with Hybrid Search Strategies

```python
import asyncio
import logging
from typing import List, Dict, Any
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor
import threading
import time
import random

# Required SDK and dependencies:
# - python-dotenv for environment variables (optional, not used here)
# - asyncio for async operations
# - threading for concurrency control
# - dataclasses for structured data

@dataclass
class SearchResult:
    id: str
    content: str
    score: float

class HybridSearch:
    def __init__(self, max_concurrent: int = 3):
        self.max_concurrent = max_concurrent
        self.lock = threading.Lock()
        self.results: List[SearchResult] = []
        self._initialize()

    def _initialize(self):
        # Simulate initialization of search components
        logging.info("Initializing hybrid search components...")
        self.results = []

    def fetch_from_vector_db(self, query: str) -> List[SearchResult]:
        # Simulate vector DB retrieval with random scores
        results = []
        for i in range(5):
            content = f"Vector DB result {i}: {query} - {random.random()}"
            results.append(SearchResult(id=f"vec_{i}", content=content, score=random.uniform(0.1, 1.0)))
        return results

    def fetch_from_keyword_db(self, query: str) -> List[SearchResult]:
        # Simulate keyword DB retrieval with exact matches
        results = []
        for i in range(3):
            content = f"Keyword DB result {i}: {query} - exact match"
            results.append(SearchResult(id=f"kw_{i}", content=content, score=1.0))
        return results

    async def execute_hybrid_search(self, query: str) -> List[SearchResult]:
        # Run both search strategies concurrently
        vector_future = asyncio.get_event_loop().run_in_executor(
            ThreadPoolExecutor(max_workers=self.max_concurrent),
            self.fetch_from_vector_db, query
        )
        keyword_future = asyncio.get_event_loop().run_in_executor(
            ThreadPool_Executor(max_workers=self.max_concurrent),
            self.fetch_from_keyword_db, query
        )

        vector_results = await vector_future
        keyword_results = await keyword_future

        # Hybrid: merge results with score weighting
        merged = []
        for r in vector_results:
            merged.append(r)
        for r in keyword_results:
            merged.append(r)

        # Sort by score descending
        merged.sort(key=lambda x: x.score, reverse=True)

        # Limit to top 3 results
        return merged[:3]

    def assert_results(self, results: List[SearchResult], query: str):
        assert len(results) >= 1, f"Failed: No results found for query '{query}'"
        assert results[0].score > 0.0, f"Failed: First result score is invalid: {results[0].score}"
        assert results[0].content.startswith(f"Vector DB result") or results[0].content.startswith(f"Keyword DB result"), f"Failed: Content does not match expected format"

def main():
    logging.basicConfig(level=logging.INFO)
    search = HybridSearch(max_concurrent=2)

    query = "machine learning"
    try:
        results = asyncio.run(search.execute_hybrid_search(query))
        search.assert_results(results, query)
        print(f"✅ Success: Retrieved {len(results)} results for '{query}'")
    except Exception as e:
        print(f"❌ Failure: {str(e)}")
        raise

if __name__ == "__main__":
    main()
