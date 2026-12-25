-- @setup: college
-- @step: Fees from 8000 to 13000, written with two comparisons.
SELECT Name, Tuition_Fees
FROM Students_Information
WHERE Tuition_Fees >= 8000
  AND Tuition_Fees <= 13000;
-- @step: The same rows with BETWEEN (both ends are included).
SELECT Name, Tuition_Fees
FROM Students_Information
WHERE Tuition_Fees [[BETWEEN 8000 AND 13000]];
-- @step: NOT BETWEEN gives every other row.
SELECT Name, Tuition_Fees
FROM Students_Information
WHERE Tuition_Fees [[NOT]] BETWEEN 8000 AND 13000;
