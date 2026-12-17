API idempotency in .NET

Idempotency keys help prevent repeated requests from executing duplicate side effects. A concurrent dictionary alone does not make a check-then-set sequence atomic. The [sample](sample/) uses ConcurrentDictionary with Lazy<Task<bool>> so overlapping callers share one operation and completed successes replay. It allows retry after explicit failure for the demonstration's side-effect-free operation. Production systems need durable state, principal/request binding, request fingerprint validation, expiry, and atomic coordination with side effects. An ambiguous exception or timeout is not proof that the side effect failed; do not blindly retry it.


💻 Small POC

See the complete sample and executable checks in the repository.

✅ Key takeaway

Validate the intended behavior and failure cases; don't extrapolate from a small example to production performance.

🔗 Full POC

https://github.com/ketu98/devpulse/tree/main/published/2026-09-28-api-idempotency-in-dotnet/sample

🏷️ #SoftwareEngineering #BackendEngineering #DotNet
