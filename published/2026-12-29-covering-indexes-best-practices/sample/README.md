<!-- Generated draft: not yet verified. Review and run before publication. -->

## What this demonstrates

This POC demonstrates covering indexes in SQL, showing how a query can retrieve all needed data from an index without accessing the underlying table, improving performance. It contrasts a fast query using a covering index with a slow query that requires a table scan due to missing index coverage.

## How it works

A table `employees` is created with columns `id`, `name`, `age`, and `department`. A covering index `(department, age, name)` is built to include all columns used in a query. Query 1 retrieves only `department`, `age`, and `name` and uses the index directly. Query 2 retrieves all columns and must access the table, resulting in a table scan.

## How to run

1. Use SQL Server, PostgreSQL, or MySQL.
2. Execute the SQL script directly in a database client (e.g., SQL Server Management Studio, DBeaver, or MySQL CLI).
3. Ensure the database supports indexes (all standard RDBMS do).

## Things to try

- Add a query that uses a non-covering index to observe table scans.
- Modify the index order to test index selectivity.
- Insert more rows to observe performance scaling.

**No SDKs, dependencies, or external tools required.**  
**No exit code enforcement in SQL.**  
**Missing setup: Database access required — review blocker.**
