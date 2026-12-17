ASP.NET Core rate limiting

The [sample](sample/) uses ASP.NET Core's built-in AddRateLimiter, UseRateLimiter and RequireRateLimiting APIs. It partitions a fixed-window limiter by the actual remote IP address, allowing ten requests per minute with no queue and returning HTTP 429 for excess requests. A fixed window can permit bursts across window boundaries. For multiple replicas, a local policy is not a shared global quota; choose an appropriate gateway or distributed limiter for that requirement. Avoid trusting arbitrary client-supplied headers as identity.


💻 Small POC

See the complete sample and executable checks in the repository.

✅ Key takeaway

Validate the intended behavior and failure cases; don't extrapolate from a small example to production performance.

🔗 Full POC

https://github.com/ketu98/devpulse/tree/main/published/2026-11-06-asp-net-core-rate-limiting/sample

🏷️ #SoftwareEngineering #BackendEngineering #DotNet
