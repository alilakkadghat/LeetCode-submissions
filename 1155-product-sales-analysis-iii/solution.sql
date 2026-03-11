# Write your MySQL query statement below
WITH ranked_sales AS(
    SELECT *,
    RANK() OVER(PARTITION BY product_id ORDER BY year)AS r
    from Sales
    )

SELECT product_id,year AS first_year,quantity,price 
FROM ranked_sales
WHERE r = 1;
