-- @db: college.db
-- @setup: empty
-- @error: yes
CREATE TABLE Students_Information (
    ID Number primary key,
    Name Text(20),
    Fathers_Name Text(20),
    Mothers_name Text(20),
    District Text(20),
    Group Text(10),
    Tution_Fees Number,
);
