-- @setup: college
-- @step: Students from Dinajpur or Dhaka, written with OR.
SELECT Name, District
FROM Students_Information
WHERE District = 'Dinajpur'
   OR District = 'Dhaka';
-- @step: The same rows with IN and a list.
SELECT Name, District
FROM Students_Information
WHERE District [[IN ('Dinajpur', 'Dhaka')]];
-- @step: NOT IN: every name except the ones in the list.
SELECT Name, District
FROM Students_Information
WHERE Name [[NOT IN ('Nasib', 'Ahnaf')]];
