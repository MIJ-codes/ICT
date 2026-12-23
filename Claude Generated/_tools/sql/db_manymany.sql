-- Textbook p597: many-to-many through the junction table Class_Routine
CREATE TABLE Teacher (
    Teacher_ID   TEXT PRIMARY KEY,
    Teacher_Name TEXT
);
INSERT INTO Teacher VALUES ('T0001', 'Towhid'), ('T0002', 'Anis'), ('T0003', 'Polash'), ('T0004', 'Rokon');
CREATE TABLE Course (
    Course_ID    TEXT PRIMARY KEY,
    Course_Title TEXT
);
INSERT INTO Course VALUES ('C0001', 'Physics'), ('C0002', 'Mathematics'), ('C0003', 'English'), ('C0004', 'Biology');
CREATE TABLE Class_Routine (
    Teacher_ID TEXT REFERENCES Teacher (Teacher_ID),
    Course_ID  TEXT REFERENCES Course (Course_ID),
    Day        TEXT,
    Time       TEXT
);
INSERT INTO Class_Routine VALUES ('T0001', 'C0002', 'Sun', '10.00-11.00'), ('T0001', 'C0004', 'Mon', '11.00-12.00'),
 ('T0002', 'C0001', 'Sun', '11.00-12.00'), ('T0004', 'C0001', 'Mon', '10.00-11.00');
