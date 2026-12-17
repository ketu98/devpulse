# In-process idempotency

Run with .NET 10: `dotnet run --project Sample.csproj`. The harness checks overlapping requests share one operation, completed successes replay, and an explicitly failed operation permits a retry. This is an in-memory illustration, not durable HTTP idempotency. In production bind keys to request identity and payload, persist statuses/results atomically, define expiry, and avoid retrying ambiguous side effects.
