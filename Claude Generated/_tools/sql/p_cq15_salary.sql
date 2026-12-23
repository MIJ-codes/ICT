-- @setup: office
SELECT Name, Designation, Salary
FROM Employee
WHERE Salary BETWEEN 30000 AND 55000
ORDER BY Name;
