-- @setup: college
-- @step: Names that start with Ah (% = any letters after it).
SELECT Name
FROM Students_Information
WHERE Name LIKE 'Ah%';
-- @step: Names whose second letter is e (_ = exactly one letter).
SELECT Name
FROM Students_Information
WHERE Name LIKE [['_e%']];
-- @step: Second letter e or a.
SELECT Name
FROM Students_Information
WHERE Name LIKE '_e%'
   [[OR Name LIKE '_a%']];
