# Write your MySQL query statement below
With 
MostactiveUser as (
    Select name from Users u
    inner join MovieRating m
    on u.user_id=m.user_id
    GROUP BY u.user_id
    order by COUNT(*) DESC, name
    LIMIT 1
),
TheBestMovieFebruary AS (
    SELECT title
    FROM
        Movies
        NATURAL JOIN MovieRating
    WHERE created_at BETWEEN '2020-02-01' AND '2020-02-29'
    GROUP BY movie_id
    ORDER BY AVG(rating) DESC, title
    LIMIT 1
)

SELECT name AS results
FROM MostactiveUser
UNION ALL
SELECT title
FROM TheBestMovieFebruary
