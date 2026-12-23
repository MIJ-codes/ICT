-- @db: hospital.db
-- @setup: empty
-- @pre: CREATE TABLE patient_covid19 (name TEXT NOT NULL, age INTEGER, address TEXT, mobile TEXT PRIMARY KEY, blood_group TEXT, test_result TEXT);
-- @show: patient_covid19
INSERT INTO patient_covid19
VALUES ('Karim', 52, 'Mirpur',
        '01711000001', 'A+', 'Positive'),
       ('Shila', 34, 'Uttara',
        '01811000002', 'B+', 'Negative');
