-- @setup: coaching
SELECT *
FROM student
WHERE NOT (class = 9
           AND section = 'morning');
