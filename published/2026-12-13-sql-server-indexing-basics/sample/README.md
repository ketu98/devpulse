## What this demonstrates

This POC demonstrates SQL Server indexing basics, showing how different index types (Clustered, Non-Clustered, and Covering) impact query performance by reducing data scans and improving retrieval speed.

## How it works

Indexes act like book indexes—allowing SQL Server to quickly locate rows instead of scanning all data. A Clustered Index determines the physical order of data, while Non-Clustered Indexes store pointers to data rows. A Covering Index includes all columns needed in a query, eliminating the need to access the table data.

## How to run

1. Create a sample table with `ID`, `Name`, and `Age` columns.
2. Insert sample data (e.g., 1000 rows).
3. Create a Non-Clustered Index on `Age`.
4. Run a query filtering by `Age` and `Name`.
5. Compare execution time with and without the index.

## Things to try

- Add a Covering Index to include both `Age` and `Name`.
- Test performance with a query that selects multiple columns.
- Remove the index and observe query slowdown.
- Try a clustered index on `ID` and compare performance.
