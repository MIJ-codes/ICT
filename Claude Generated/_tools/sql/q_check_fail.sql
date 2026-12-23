-- @db: school.db
-- @setup: empty
-- @pre: CREATE TABLE Homework (Classroll INTEGER PRIMARY KEY, Name TEXT NOT NULL, FourthSubject TEXT DEFAULT 'Computer' CHECK (FourthSubject IN ('Computer', 'Mathematics', 'Biology')), TuitionFees INTEGER CHECK (TuitionFees BETWEEN 1000 AND 2000));
-- @error: yes
INSERT INTO Homework
VALUES (1, 'Rafi', 'Biology', 2500);
