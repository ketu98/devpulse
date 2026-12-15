## What this demonstrates

This POC shows how to analyze and optimize SQL query performance using execution plans. Execution plans visualize how a query is executed step-by-step, revealing operations like scans, joins, and indexes used.

## How it works

By running a query and retrieving its execution plan, you can identify bottlenecks—such as full table scans or inefficient joins. The plan shows operator costs, estimated rows, and access methods, helping you decide whether to add indexes or restructure queries.

## How to run

1. Run a sample query on a SQL server (e.g., SQL Server, PostgreSQL).
2. Use `EXPLAIN` (or `EXPLAIN PLAN`) to generate the execution plan.
3. Review the output for operations like "Seq Scan", "Index Scan", or "Nested Loop".
4. Look for high-cost operations and consider adding indexes or rewriting the query.

## Things to try

- Compare a query with and without an index.
- Test different join orders or table order.
- Add a WHERE clause to reduce data scanned.
- Use `EXPLAIN ANALYZE` for actual runtime data (if supported).
