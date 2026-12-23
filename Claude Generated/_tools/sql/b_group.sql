-- @setup: college
-- @step: One row per group, with the total fees of the group.
SELECT "Group", SUM(Tuition_Fees)
FROM Students_Information
GROUP BY "Group";
-- @step: HAVING keeps only some groups (it tests the groups, WHERE tests the rows).
SELECT "Group", SUM(Tuition_Fees)
FROM Students_Information
GROUP BY "Group"
[[HAVING "Group" = 'Humanities']]
   [[OR "Group" = 'Science']];
-- @step: The average fee of each group; keep groups whose average is above 10000.
SELECT "Group", [[AVG(Tuition_Fees)]]
FROM Students_Information
GROUP BY "Group"
[[HAVING AVG(Tuition_Fees) > 10000]];
-- @step: All clauses: WHERE first picks rows, then GROUP BY, HAVING, ORDER BY.
SELECT "Group", AVG(Tuition_Fees)
FROM Students_Information
[[WHERE District <> 'Rangpur']]
GROUP BY "Group"
HAVING AVG(Tuition_Fees) > 10000
[[ORDER BY "Group" DESC]];
