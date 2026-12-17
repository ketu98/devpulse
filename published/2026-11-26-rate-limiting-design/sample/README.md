# Designing Efficient Rate Limiting Strategies for Scalable Systems

An in-process sliding-window log limits admissions per key using a monotonic clock and a lock around each decision. Injected time verifies expiration without sleeping. Distributed deployments need shared atomic state or a gateway; inactive-key cleanup and bounded cardinality should be added before production use.

## Run

From this directory, with Python 3.12:

```bash
python main.py
```

The assertions are executable checks, not performance benchmarks. The sample raises an error if an expected result is not met.
