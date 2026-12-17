SET NOCOUNT ON;
CREATE TABLE #Sales(Id int PRIMARY KEY, Category varchar(10), Amount int);
INSERT #Sales VALUES (1,'A',10),(2,'A',20),(3,'B',40);
;WITH Totals AS (SELECT Category,SUM(Amount) AS Total FROM #Sales GROUP BY Category)
SELECT Category,Total INTO #ViaCte FROM Totals;
SELECT Category,SUM(Amount) AS Total INTO #ViaTemp FROM #Sales GROUP BY Category;
CREATE UNIQUE CLUSTERED INDEX IX_Category ON #ViaTemp(Category);
IF EXISTS (SELECT Category,Total FROM #ViaCte EXCEPT SELECT Category,Total FROM #ViaTemp)
    OR EXISTS (SELECT Category,Total FROM #ViaTemp EXCEPT SELECT Category,Total FROM #ViaCte)
    THROW 51000,'CTE and temp results differ',1;
IF (SELECT Total FROM #ViaTemp WHERE Category='A')<>30 THROW 51001,'Wrong aggregate',1;
SELECT * FROM #ViaTemp ORDER BY Category;
SELECT SUM(Total) AS GrandTotal FROM #ViaTemp;
DROP TABLE #ViaTemp,#ViaCte,#Sales;
PRINT 'PASS: same aggregation; temporary result reused in a second statement';
