-- @setup: college
-- @pre: CREATE TABLE Students AS SELECT ID, Name, "Group", Tuition_Fees FROM Students_Information;
-- @structure: Students
ALTER TABLE Students
ADD Fathersname TEXT(25);
