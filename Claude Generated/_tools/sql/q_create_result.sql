-- @pre: DROP TABLE Result;
-- @structure: Result
CREATE TABLE Result (
    ID      INTEGER NOT NULL
            REFERENCES Student (ID),
    Roll    INTEGER NOT NULL,
    Subject TEXT NOT NULL,
    Marks   REAL,
    PRIMARY KEY (ID, Roll, Subject)
);
