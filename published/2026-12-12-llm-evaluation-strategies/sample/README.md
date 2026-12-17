# Comprehensive Strategies for Evaluating Large Language Models

Evaluate a deterministic mock sentiment classifier using a labeled set, accuracy and macro-F1. The intentionally incorrect negated example shows why accuracy alone is insufficient. Real LLM evaluation additionally needs representative held-out data, task-specific rubrics, human review and reproducibility controls; this sample does not benchmark a real LLM.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
