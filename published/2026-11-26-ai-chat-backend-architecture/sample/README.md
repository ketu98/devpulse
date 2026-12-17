# Designing a Scalable AI Chat Backend with Real-Time Processing

A local async generator demonstrates streaming chunks, independent session histories and serialized requests per session. It uses a mock response, not an HTTP/WebSocket server or actual LLM. A deployed backend would need authentication, durable storage, bounded concurrency, cancellation and transport backpressure.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
