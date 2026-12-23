-- CQ8 / CQ13: student_info and result
CREATE TABLE student_info (
    Roll INTEGER PRIMARY KEY,
    Name TEXT
);
INSERT INTO student_info VALUES (1, 'Mizanur Rahman'), (10, 'Mosharraf Hossain'), (2, 'Tahmid Rafi');
CREATE TABLE result (
    Roll    INTEGER REFERENCES student_info (Roll),
    Subject TEXT,
    Marks   REAL,
    PRIMARY KEY (Roll, Subject)
);
INSERT INTO result VALUES (1, 'Bangla', 79), (1, 'English', 76), (1, 'Mathematics', 74), (10, 'Bangla', 82),
 (10, 'English', 70), (10, 'Mathematics', 98), (2, 'Bangla', 75), (2, 'English', 80), (2, 'Mathematics', 100);
