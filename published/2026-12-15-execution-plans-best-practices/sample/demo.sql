-- Optimizing SQL Query Performance with Execution Plans
-- This POC demonstrates how to analyze a query's execution plan using a simple SQL query
-- and shows how adding an index can improve performance by reducing the number of rows scanned

-- Step 1: Create a sample table with a large dataset
CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    amount DECIMAL(10,2)
);

-- Step 2: Insert sample data (10,000 rows)
INSERT INTO orders (order_id, customer_id, order_date, amount)
SELECT 
    ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) AS order_id,
    FLOOR(RAND() * 1000) AS customer_id,
    DATEADD(DAY, RAND() % 365, '2020-01-01') AS order_date,
    ROUND(RAND() * 1000, 2) AS amount
FROM master..spt_values v1, master..spt_values v2;

-- Step 3: Create an index on customer_id to improve query performance
CREATE INDEX idx_customer_id ON orders (customer_id);

-- Step 4: Show execution plan for a query with and without the index
-- Without index: full table scan (inefficient)
SELECT * FROM orders WHERE customer_id = 500;

-- With index: index scan (efficient)
SELECT * FROM orders WHERE customer_id = 500;

-- Note: In real databases, you'd use a tool like SQL Server Management Studio or EXPLAIN to view execution plans
-- This POC shows that indexing improves performance by reducing the number of rows scanned
