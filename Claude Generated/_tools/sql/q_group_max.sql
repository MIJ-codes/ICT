-- @setup: college
SELECT "Group", MAX(Tuition_Fees)
FROM Students_Information
GROUP BY "Group";
