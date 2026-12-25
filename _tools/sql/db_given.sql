-- Two tables given in a CQ (Rangpur Cadet College test paper 2026, Q8, Address left out, DOB and GPA added):
-- the worked examples "data types of the fields" and "which relation is possible".
CREATE TABLE Student_Information (
    Roll       INTEGER PRIMARY KEY,
    Name       TEXT,
    Department TEXT,
    DOB        TEXT,
    GPA        REAL
);
INSERT INTO Student_Information VALUES
 (101, 'Shahid', 'Science', '12/03/2007', 5.0),
 (102, 'Farabi', 'Business Studies', '05/08/2007', 4.75),
 (103, 'Nishat', 'Science', '21/01/2008', 4.92),
 (104, 'Provati', 'Humanities', '30/11/2007', 4.5);
CREATE TABLE Result (
    Roll    INTEGER REFERENCES Student_Information (Roll),
    Subject TEXT,
    Mark    INTEGER,
    Grade   TEXT,
    PRIMARY KEY (Roll, Subject)
);
INSERT INTO Result VALUES (101, 'Biology', 85, 'A+'), (102, 'Accounting', 70, 'A'), (102, 'Bangla', 87, 'A+'),
 (103, 'English', 90, 'A+');
