-- @db: college.db
-- @setup: empty
-- @structure: Students_Information
CREATE TABLE Students_Information (
    ID           INTEGER PRIMARY KEY,
    Name         TEXT(20),
    Fathers_Name TEXT(20),
    Mothers_Name TEXT(20),
    District     TEXT(20),
    "Group"      TEXT(10),
    Tuition_Fees INTEGER
);
