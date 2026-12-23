-- @setup: college
SELECT Name || ' (' || District || ')'
         AS Student,
       Tuition_Fees * 12 AS Yearly
FROM Students_Information;
