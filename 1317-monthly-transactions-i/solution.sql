# Write your MySQL query statement below
SELECT 
DATE_FORMAT(trans_date, '%Y-%m') AS month,
country,
COUNT(id) AS trans_count,
SUM(CASE WHEN state='approved' THEN 1 else 0 END) AS approved_count,
Sum(amount) AS trans_total_amount,
Sum(CASE WHEN state='approved'Then amount else 0 END)As approved_total_amount
from Transactions
group by month,country;
