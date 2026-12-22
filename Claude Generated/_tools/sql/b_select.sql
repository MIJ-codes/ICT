-- @step: Every column (*) of every row.
SELECT *
FROM Student;
-- @step: Only the columns named, in that order.
SELECT [[Name, Class, Roll]]
FROM Student;
-- @step: Only the rows where the condition is true.
SELECT Name, Class, Roll
FROM Student
[[WHERE Class = 6]];
-- @step: The rows are sorted by Roll (ASC, small to big, is the default).
SELECT Name, Class, Roll
FROM Student
WHERE Class = 6
[[ORDER BY Roll]];
