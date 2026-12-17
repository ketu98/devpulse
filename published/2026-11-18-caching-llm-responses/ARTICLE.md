# Caching LLM Responses for Improved Performance and Efficiency

Exact-response caching reduces repeated generation calls when caching is appropriate. The sample includes tenant and model identity, prompt, generation parameters and TTL in its behavior, and counts mock calls instead of claiming latency gains. An actual key must cover system instructions, retrieval corpus, model version and all relevant settings. Avoid caching sensitive or personalized outputs across authorization boundaries.

See the [complete sample and run instructions](sample/). The previous article has been corrected to remove unsupported experimental claims and to match the actual implementation.
