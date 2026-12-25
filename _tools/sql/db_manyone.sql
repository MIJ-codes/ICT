-- Textbook p597: many-to-one (many teachers, one course each)
CREATE TABLE Course (
    Course_ID    TEXT PRIMARY KEY,
    Course_Title TEXT,
    Credit       INTEGER
);
INSERT INTO Course VALUES ('C0001', 'Physics', 3), ('C0002', 'Mathematics', 3), ('C0003', 'English', 3),
 ('C0004', 'Biology', 3);
CREATE TABLE Teacher (
    Teacher_ID   TEXT PRIMARY KEY,
    Teacher_Name TEXT,
    Course_ID    TEXT REFERENCES Course (Course_ID)
);
INSERT INTO Teacher VALUES ('T0001', 'Shakil', 'C0001'), ('T0002', 'Tanvir', 'C0002'), ('T0003', 'Razzak', 'C0001'),
 ('T0004', 'Badhan', 'C0004');
