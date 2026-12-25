-- @pre: INSERT INTO Student (ID, Name) VALUES (10013, 'Nadia Islam');
SELECT ID, Name, Class
FROM Student
WHERE Class IS NULL;
