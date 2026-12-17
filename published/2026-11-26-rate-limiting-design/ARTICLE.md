# Designing Efficient Rate Limiting Strategies for Scalable Systems

An in-process sliding-window log limits admissions per key using a monotonic clock and a lock around each decision. Injected time verifies expiration without sleeping. Distributed deployments need shared atomic state or a gateway; inactive-key cleanup and bounded cardinality should be added before production use.

See the [complete sample and run instructions](sample/). The previous article has been corrected to remove unsupported experimental claims and to match the actual implementation.
