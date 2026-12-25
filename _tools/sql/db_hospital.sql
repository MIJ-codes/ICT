-- CQ10 (BSMMU plasma bank): patient
CREATE TABLE patient (
    name    TEXT,
    gender  TEXT,
    age     INTEGER,
    blood   TEXT,
    contact TEXT
);
INSERT INTO patient VALUES ('Zahid', 'Male', 45, 'O+', '02918205'), ('Sabina', 'Female', 50, 'B+', '02918305'),
 ('Malek', 'Male', 60, 'AB+', '02918504'), ('Rahim', 'Male', 35, 'O+', '02918702'), ('Anika', 'Male', 25, 'O+', '02918901');
