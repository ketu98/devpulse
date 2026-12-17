# Comparing SQL Server execution plans

Run demo.sql in an SQL Server session (for example, SSMS). The script constructs 100,000 deterministic rows in a local temporary table, captures the same query before and after creating a covering nonclustered index, and reports actual execution plans and logical reads. Compare access operators and logical reads; the optimizer chooses the plan, so a particular seek or improvement is not guaranteed. No permanent user table is changed.
