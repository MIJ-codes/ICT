-- Textbook p596: a one-to-one relation (each teacher teaches one course, each course has one teacher)
CREATE TABLE Teacher (
    Teacher_ID   TEXT PRIMARY KEY,
    Teacher_Name TEXT
);
INSERT INTO Teacher VALUES ('T0001', 'Shakil'), ('T0002', 'Tanvir'), ('T0003', 'Nawreen'), ('T0004', 'Badhan');
CREATE TABLE Course (
    Teacher_ID   TEXT PRIMARY KEY REFERENCES Teacher (Teacher_ID),
    Course_ID    TEXT,
    Course_Title TEXT,
    Credit       INTEGER
);
INSERT INTO Course VALUES ('T0001', 'C0001', 'Physics', 3), ('T0002', 'C0002', 'Mathematics', 3),
 ('T0003', 'C0003', 'English', 3), ('T0004', 'C0004', 'Biology', 3);
