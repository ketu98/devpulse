# ctes vs temp tables in sql

SQL Server CTEs name a query expression scoped to one following statement; they are not guaranteed to materialize. Local temporary tables can persist across statements in a session, support indexes and statistics, and incur materialization/tempdb overhead. This POC verifies equivalent aggregates and reuses a temporary table. Performance depends on the query, cardinality and optimizer plan—not a blanket rule.

See the [sample and run instructions](sample/). Unsupported measurements from the original article have been removed.
