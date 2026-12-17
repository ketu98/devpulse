# Defending Against Prompt Injection in AI Systems

Prompt injection cannot be reliably prevented by matching a handful of words. Treat model output and retrieved content as untrusted. The offline POC illustrates an independent, fail-closed tool allowlist and per-resource authorization; it is not a comprehensive prompt-injection detector. Apply least privilege, validate arguments, require human approval for high-impact actions, and keep secrets out of model-visible context.

See the [complete sample and run instructions](sample/). The previous article has been corrected to remove unsupported experimental claims and to match the actual implementation.
