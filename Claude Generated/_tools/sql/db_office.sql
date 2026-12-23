-- CQ14 (Staff) and CQ15 (Employee)
CREATE TABLE Staff (
    ID          INTEGER PRIMARY KEY,
    Name        TEXT,
    District    TEXT,
    Designation TEXT,
    Salary      INTEGER
);
INSERT INTO Staff VALUES (701, 'Ratul', 'Sylhet', 'Lecturer', 20000), (702, 'Rana', 'Dhaka', 'Officer', 10000),
 (703, 'Tanjil', 'Sylhet', 'Accountant', 13000);
CREATE TABLE Employee (
    ID          INTEGER PRIMARY KEY,
    Name        TEXT,
    Designation TEXT,
    B_Date      TEXT,
    Salary      REAL
);
INSERT INTO Employee VALUES (1001, 'Anika Azad', 'Manager', '5/28/1980', 40000), (1002, 'Shafin Hasan', 'Officer', '12/31/1978', 25000),
 (1003, 'Abrar Azad', 'Accountant', '3/13/1970', 50000), (1004, 'Kamal Ahmed', 'Executive', '5/15/1975', 22000),
 (1005, 'Jewel Rana', 'Officer', '12/23/1982', 26000), (1006, 'Ratan Sarker', 'Officer', '12/23/1980', 25000);
