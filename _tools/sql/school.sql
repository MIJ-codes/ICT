-- The running example of Chapter 6 (textbook pp. 606, 609, 613): school.db
CREATE TABLE Student (
    ID    INTEGER NOT NULL,
    Name  TEXT NOT NULL,
    Roll  INTEGER,
    Class INTEGER,
    DOB   TEXT,
    PRIMARY KEY (ID)
);
INSERT INTO Student (ID, Name, Roll, Class, DOB) VALUES (9001, 'Md. Aminul Islam', 1, 9, '02/04/2005');
INSERT INTO Student (ID, Name, Roll, Class, DOB) VALUES (6005, 'Md. Saiful Islam', 12, 6, '13/06/2008');
INSERT INTO Student (ID, Name, Roll, Class, DOB) VALUES (10012, 'Mostafa Omar', 45, 10, '27/11/2004');
INSERT INTO Student (ID, Name, Roll, Class, DOB) VALUES (3015, 'Fatema Raka', 2, 3, '22/07/2011');
INSERT INTO Student (ID, Name, Roll, Class, DOB) VALUES (6054, 'Sayeda Sharmin', 8, 6, '07/09/2007');
CREATE TABLE Result (
    ID      INTEGER NOT NULL REFERENCES Student (ID),
    Roll    INTEGER NOT NULL,
    Subject TEXT NOT NULL,
    Marks   REAL,
    PRIMARY KEY (ID, Roll, Subject)
);
-- the textbook's rows as printed (3015 roll 1 and 6054 roll 12 disagree with Student: a textbook mistake)
INSERT INTO Result (ID, Roll, Subject, Marks) VALUES
 (9001, 1, 'Math', 83), (9001, 1, 'Physics', 78.5), (6054, 12, 'Chemistry', 75),
 (10012, 45, 'Math', 64), (3015, 1, 'English', 88), (6054, 8, 'Bangla', 77);
