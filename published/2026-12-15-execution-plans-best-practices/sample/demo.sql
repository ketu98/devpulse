-- Run in SQL Server using a single session. Only session-local temporary data is created.
CREATE TABLE #Orders (OrderId int PRIMARY KEY, CustomerId int NOT NULL, Amount decimal(10,2) NOT NULL);
;WITH D AS (SELECT n FROM (VALUES (0),(1),(2),(3),(4),(5),(6),(7),(8),(9)) d(n)),
N AS (SELECT ROW_NUMBER() OVER (ORDER BY a.n,b.n,c.n,d.n,e.n) AS n FROM D a CROSS JOIN D b CROSS JOIN D c CROSS JOIN D d CROSS JOIN D e)
INSERT INTO #Orders SELECT n, n % 1000, CAST(n % 10000 AS decimal(10,2)) FROM N;
SET STATISTICS IO ON;
SET STATISTICS XML ON;
-- Baseline: no secondary index.
SELECT OrderId, Amount FROM #Orders WHERE CustomerId = 500;
SET STATISTICS XML OFF;
CREATE NONCLUSTERED INDEX IX_Customer ON #Orders(CustomerId) INCLUDE (Amount);
SET STATISTICS XML ON;
-- Same query and data after creating the covering index.
SELECT OrderId, Amount FROM #Orders WHERE CustomerId = 500;
SET STATISTICS XML OFF;
SET STATISTICS IO OFF;
DROP TABLE #Orders;
