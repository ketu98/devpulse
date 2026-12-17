# Building AI Agents in Python: A Practical Guide

A minimal deterministic agent illustrates selecting a read-only tool, consuming its observation, returning a result and enforcing a step budget and supported goals. It is a rule-based workflow, not a trained or LLM-powered agent; a real agent may choose among tools dynamically but still needs independent authorization and explicit limits.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
