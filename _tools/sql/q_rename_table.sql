-- @setup: college
-- @pre: CREATE TABLE student_info AS SELECT ID, Name, "Group", Tuition_Fees FROM Students_Information;
-- @tables: yes
ALTER TABLE student_info
RENAME TO Students;
