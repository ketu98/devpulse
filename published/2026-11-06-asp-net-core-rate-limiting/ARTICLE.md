# ASP.NET Core rate limiting

The [sample](sample/) uses ASP.NET Core's built-in AddRateLimiter, UseRateLimiter and RequireRateLimiting APIs. It partitions a fixed-window limiter by the actual remote IP address, allowing ten requests per minute with no queue and returning HTTP 429 for excess requests. A fixed window can permit bursts across window boundaries. For multiple replicas, a local policy is not a shared global quota; choose an appropriate gateway or distributed limiter for that requirement. Avoid trusting arbitrary client-supplied headers as identity.
