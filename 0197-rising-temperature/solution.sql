# Write your MySQL query statement below
SELECT a.id from Weather a 
left join Weather b
on DATEDIFF(a.recordDate,b.recordDate)=1
where a.temperature>b.temperature;
