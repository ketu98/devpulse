# Implementing Polly Retry and Circuit Breaker Patterns in .NET

Polly v8 resilience pipelines implement retry and sampling-based circuit breaking. The sample independently tests two retry attempts before success and verifies that an open circuit prevents the next call after a defined failure threshold. It uses deterministic local failures, not network requests. Real retries should be limited to transient failures and safe/idempotent actions, with appropriate delays, jitter and deadlines.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
