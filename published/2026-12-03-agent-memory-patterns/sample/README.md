# Agent Memory Patterns: Designing Persistent and Contextual Recall in AI Systems

A local SQLite memory store demonstrates explicit session-scoped key/value persistence, including reopening the database, and safe parameterized lookups. Session IDs must be derived from authenticated identity in a real service. It is not semantic retrieval and does not claim latency measurements. Retention, encryption, and access controls are separate production concerns.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
