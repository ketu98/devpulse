SET NOCOUNT ON;
CREATE TABLE #Users(Id int PRIMARY KEY, CreatedAt datetime2 NOT NULL, Name varchar(20));
INSERT #Users VALUES
(1,'2025-01-01','one'),(2,'2025-01-02','two'),(3,'2025-01-02','three'),
(4,'2025-01-03','four'),(5,'2025-01-03','five'),(6,'2025-01-04','six');
CREATE INDEX IX_Cursor ON #Users(CreatedAt DESC,Id DESC) INCLUDE(Name);
SELECT TOP (2) Id,CreatedAt,Name INTO #FirstPage FROM #Users ORDER BY CreatedAt DESC,Id DESC;
DECLARE @lastDate datetime2,@lastId int;
SELECT TOP (1) @lastDate=CreatedAt,@lastId=Id FROM #FirstPage ORDER BY CreatedAt ASC,Id ASC;
SELECT Id,CreatedAt,Name INTO #OffsetPage FROM #Users ORDER BY CreatedAt DESC,Id DESC OFFSET 2 ROWS FETCH NEXT 2 ROWS ONLY;
SELECT TOP (2) Id,CreatedAt,Name INTO #KeysetPage FROM #Users WHERE CreatedAt<@lastDate OR (CreatedAt=@lastDate AND Id<@lastId) ORDER BY CreatedAt DESC,Id DESC;
IF EXISTS(SELECT Id FROM #OffsetPage EXCEPT SELECT Id FROM #KeysetPage)
   OR EXISTS(SELECT Id FROM #KeysetPage EXCEPT SELECT Id FROM #OffsetPage)
   OR (SELECT COUNT(*) FROM #KeysetPage)<>2
   OR EXISTS(SELECT Id FROM #FirstPage INTERSECT SELECT Id FROM #KeysetPage)
   THROW 51000,'Pagination mismatch',1;
SELECT * FROM #OffsetPage ORDER BY CreatedAt DESC,Id DESC;
SELECT * FROM #KeysetPage ORDER BY CreatedAt DESC,Id DESC;
DROP TABLE #FirstPage,#OffsetPage,#KeysetPage,#Users;
PRINT 'PASS: composite cursor handles tied timestamps without duplicates';
