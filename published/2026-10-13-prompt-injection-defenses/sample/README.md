# Defending Against Prompt Injection in AI Systems

Prompt injection cannot be reliably prevented by matching a handful of words. Treat model output and retrieved content as untrusted. The offline POC illustrates an independent, fail-closed tool allowlist and per-resource authorization; it is not a comprehensive prompt-injection detector. Apply least privilege, validate arguments, require human approval for high-impact actions, and keep secrets out of model-visible context.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
