-- Textbook pp.615-621: Students_Information (Group is a reserved word: written "Group").
-- Rows 3-5 are the textbook's; rows 6-8 are added so that every group has more than one row.
CREATE TABLE Students_Information (
    ID           INTEGER PRIMARY KEY,
    Name         TEXT(20),
    Fathers_Name TEXT(20),
    Mothers_Name TEXT(20),
    District     TEXT(20),
    "Group"      TEXT(10),
    Tuition_Fees INTEGER
);
INSERT INTO Students_Information VALUES
 (3, 'Real', 'Dabirul', 'Rebeka', 'Dinajpur', 'Science', 13000),
 (4, 'Nasib', 'Rahim', 'Amena', 'Dinajpur', 'Humanities', 8000),
 (5, 'Ahnaf', 'Karim', 'Jannat', 'Dhaka', 'Business', 15000),
 (6, 'Tanha', 'Jamal', 'Ruma', 'Dhaka', 'Science', 12000),
 (7, 'Rafi', 'Habib', 'Salma', 'Rangpur', 'Humanities', 9000),
 (8, 'Mehedi', 'Alam', 'Nasrin', 'Dinajpur', 'Business', 14000);
