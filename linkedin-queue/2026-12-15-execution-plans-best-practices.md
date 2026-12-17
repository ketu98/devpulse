Comparing SQL Server execution plans

The [sample](sample/) compares an identical selective query on deterministic test data before and after creating a covering nonclustered index. SQL Server's STATISTICS XML and STATISTICS IO expose the actual plan and logical reads. Inspect the access operator, estimated versus actual rows, residual predicates and logical reads. A seek is not always cheaper than a scan, and adding indexes increases storage and write-maintenance costs. The optimizer can choose another plan based on statistics and cost. This controlled example makes no fabricated performance claims.


💻 Small POC

See the complete sample and executable checks in the repository.

✅ Key takeaway

Validate the intended behavior and failure cases; don't extrapolate from a small example to production performance.

🔗 Full POC

https://github.com/ketu98/devpulse/tree/main/published/2026-12-15-execution-plans-best-practices/sample

🏷️ #SoftwareEngineering #BackendEngineering #SQLServer
