-- @pre: ALTER TABLE Student ADD Section TEXT;
-- @show: Student
UPDATE Student
SET Section = 'A'
WHERE Class = 6;
