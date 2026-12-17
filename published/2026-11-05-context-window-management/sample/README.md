# Effective Context Window Management in AI Systems

Context management must reserve output capacity and account for serialized messages using the actual model tokenizer. The demonstration accepts a counting callback and uses a clearly labeled word-count proxy only for a deterministic test; it preserves system instructions, the current user message, whole turns and original input. It rejects mandatory content that cannot fit.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
