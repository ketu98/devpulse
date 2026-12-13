-- SQL Server Indexing Basics: Optimize Query Performance with Essential Index Types
-- POC: Demonstrate the impact of a clustered index on query performance using a simple table

-- Create a sample table with a large dataset
CREATE TABLE Employees (
    EmployeeID INT IDENTITY(1,1) PRIMARY KEY,
    FirstName NVARCHAR(50),
    LastName NVARCHAR(50),
    Department NVARCHAR(50),
    Salary DECIMAL(10,2),
    HireDate DATE
);

-- Insert sample data
INSERT INTO Employees (FirstName, LastName, Department, Salary, HireDate)
SELECT 'John', 'Doe', 'Engineering', 75000.00, '2020-01-15'
UNION ALL SELECT 'Jane', 'Smith', 'Marketing', 65000.00, '2019-03-20'
UNION ALL SELECT 'Bob', 'Johnson', 'Sales', 60000.00, '2021-06-10'
UNION ALL SELECT 'Alice', 'Brown', 'Engineering', 78000.00, '2018-11-05'
UNION ALL SELECT 'Charlie', 'Davis', 'HR', 58000.00, '2022-02-28'
-- Add 1000 rows for realistic performance testing
-- (In real use, use a loop or script to generate more rows)

-- Query performance: Without index, scan entire table
SELECT FirstName, LastName, Department, Salary
FROM Employees
WHERE Department = 'Engineering';

-- Add a non-clustered index on Department to improve query performance
CREATE NONCLUSTERED INDEX IX_Employees_Department
ON Employees (Department);

-- Re-run the query to show improved performance (in practice, this reduces I/O)
SELECT FirstName, LastName, Department, Salary
FROM Employees
WHERE Department = 'Engineering';
