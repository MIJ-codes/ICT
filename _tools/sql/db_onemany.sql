-- Textbook p596: one-to-many (one teacher, many courses)
CREATE TABLE Teacher (
    Teacher_ID   TEXT PRIMARY KEY,
    Teacher_Name TEXT
);
INSERT INTO Teacher VALUES ('T0001', 'Shakil'), ('T0002', 'Tanvir'), ('T0003', 'Razzak'), ('T0004', 'Badhan');
CREATE TABLE Course (
    Course_ID    TEXT PRIMARY KEY,
    Course_Title TEXT,
    Credit       INTEGER,
    Teacher_ID   TEXT REFERENCES Teacher (Teacher_ID)
);
INSERT INTO Course VALUES ('C0001', 'Physics', 3, 'T0001'), ('C0002', 'Mathematics', 3, 'T0001'),
 ('C0003', 'English', 3, 'T0003'), ('C0004', 'Biology', 3, 'T0004');
