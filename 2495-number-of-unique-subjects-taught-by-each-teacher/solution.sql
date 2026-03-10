# Write your MySQL query statement below
SELECT  teacher_id,Count(distinct subject_id) as cnt
from Teacher
group by teacher_id;
