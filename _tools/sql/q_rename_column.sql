-- @setup: college
-- @pre: CREATE TABLE Students AS SELECT ID, Name, "Group", Tuition_Fees FROM Students_Information;
-- @pre: ALTER TABLE Students ADD Fathersname TEXT(25);
-- @structure: Students
ALTER TABLE Students
RENAME COLUMN Fathersname TO Father;
