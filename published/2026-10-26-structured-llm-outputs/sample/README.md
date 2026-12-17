# Structured LLM Outputs for Consistent and Reliable AI Responses

Structured output requires more than wrapping free text in JSON. This POC validates a small strict schema against raw mock model responses, rejects invalid or extra fields, and does not fabricate confidence. Use provider-supported schema constraints where available, then validate independently. Schema validity does not establish factual accuracy or source validity.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
