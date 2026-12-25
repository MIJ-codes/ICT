-- @db: school.db
-- @setup: empty
-- @structure: Student
CREATE TABLE Student (
    ID    INTEGER NOT NULL,
    Name  TEXT NOT NULL,
    Roll  INTEGER,
    Class INTEGER,
    DOB   TEXT,
    PRIMARY KEY (ID)
);
