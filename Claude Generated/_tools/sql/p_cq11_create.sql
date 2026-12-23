-- @db: hospital.db
-- @setup: empty
-- @structure: patient_covid19
CREATE TABLE patient_covid19 (
    name        TEXT NOT NULL,
    age         INTEGER,
    address     TEXT,
    mobile      TEXT PRIMARY KEY,
    blood_group TEXT,
    test_result TEXT
);
