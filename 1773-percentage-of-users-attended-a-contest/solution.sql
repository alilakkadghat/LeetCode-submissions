# Write your MySQL query statement below
SELECT R.contest_id,ROUND(COUNT(distinct U.user_id) * 100 / (SELECT COUNT(*) FROM Users), 2) 
AS percentage from Register R
left join Users U on R.user_id=U.user_id
group by contest_id
order by percentage desc,R.contest_id asc;
