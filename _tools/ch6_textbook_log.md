# Chapter 6 textbook, read page by page (for the coverage table)

Source: ../Sources/ICT C6.pdf (scanned, index i = page 587+i). Every heading, Remember/Know That box, list.

## p587 (i0) Chapter opener
- Keywords: Database, Relational Database, DBMS/RDBMS, SQL, Primary Key, Foreign Key, Composite Primary Key,
  Database Relation, Query, SQLite, Data Security.
- Intro: database = collection of organized data; DBMS used to create/manage databases; retrieve with conditions.
- Learn: concept of DB management, functions, concept/characteristics/description of RDBMS; practical: creating DB.
- Lesson plan: L1-2 Database Management; L3-4 Relational Database; L5-6 Database Relation; L7-9 SQL;
  L10-13 Creating a Database; L14-17 Tasks in Editing a Database; L18-19 Editing Records; L20-21 Database Security;
  L22-23 RDBMS; L24-25 Corporate Database.

## p588 (i1) 6.1 Database Management
- Jnanogriho College story: paper notebooks per student, register for teachers.
- 5 problems: difficult to find information; chances of mistakes (same info in different places, mismatch);
  needed too much space; hard to add new data; almost impossible to make reports (science class 11 >90 Bangla).
- DBMS = big digital file cabinet. Will have: 1 Tables (boxes per type: students, teachers, books, results);
  2 Records/Rows (a card per item); 3 Fields/Columns (spaces on the card); 4 Relationships (Student ID links
  students box to results box; Teacher ID).

## p589 (i2) What does a DBMS do; 6.1.1 Computer Memory and File; 6.2 Database
- DBMS does 4 things: storing, retrieving (list of class 11 students), updating (phone number changes in one
  place, reflects everywhere), deleting. In short: DBMS = software controlling storing, managing, retrieving,
  updating data; keeps it secure.
- 6.1.1: RAM (primary) loses data at power off; secondary memory/storage (hard disk, floppy, CD-ROM) keeps it.
  Memory 3 types: main/primary, secondary, cache. Files: company address book program; adding email needs program
  change, searching by email needs new function: hard for programmers; DBMS makes it easier.
- Remember: programs+data in main memory for processing; permanent = secondary; memory 3 types.
- 6.2 Database: data = records, base = place/collection; literal meaning: collection of records on a related
  topic; made of one or more related files or tables; big digital file cabinet.
  Purposes (start): storing information; retrieving information ...
  (cont.) managing information (add/change/delete); data security (privacy, safety). DBMS used to manage.
- Two types: Relational (traditional, integrity, well-defined structure, complex transactions: finance,
  e-commerce; MySQL, PostgreSQL, Oracle, SQL Server) and NoSQL ("Not only SQL", non-relational, modern apps, big
  data, unstructured/semi-structured, scale fast: real-time web analytics, CMS, IoT; MongoDB, Cassandra, Redis,
  Neo4j, Couchbase). Relational = structure+consistency; NoSQL = flexibility+scalability.
- Remember (p590): literally database = collection of data; mainly two types; system storing large amount = database.
- Individual work: five uses of a database.

## p590-591 (i3-i4) Lesson 3-4, 6.3 Relational Database
- Data in tables; table has two parts: header (column names + data type) and body (rows from the 2nd).
- Column = attribute/field: property of an entity set; also called data items, data elements, data fields, items,
  elementary items, object properties. Student_info entity: attributes Id, Name.
- Row/Record = entity: identifies an object; each record in a data file is an entity.
- Attribute value: Student_Info Id, Name, Address = 001, Shiuli, Tangail.
- Entity set/table: collection of similar entities; data files/tables are entity sets; rows+columns; core of RDBMS;
  easy to sort, filter, calculate.
- Popular RDBs: Oracle, SQL Server, MySQL, PostgreSQL, Access, Visual FoxPro, SQLite; free/open-source: MySQL,
  PostgreSQL, SQLite. Figure: logos.
- Remember (p591): table has two parts; MySQL/SQLite/PostgreSQL free open-source; attribute; entity set; table.
- Individual work: draw a table and label header, body, record/entity.

## p591-592 (i4-i5) 6.3.1 Null Value, 6.3.2 NOT NULL
- NULL = no data, unknown or not applicable; not 0, not '' , not blank space.
- Features: 1 absence of data (not of any type); 2 not zero/empty (NULL missing, 0 number, '' a value);
  3 maths/comparison: number+NULL = NULL; NULL=5, NULL=NULL give UNKNOWN/False; 4 constraints: NOT NULL prevents;
  PRIMARY KEY column always NOT NULL; UNIQUE usually allows NULLs (varies).
- Know That: constraint = rules so data stays correct; at creation (or ALTER): NOT NULL, UNIQUE, PRIMARY KEY
  (unique+not null, each table has one), FOREIGN KEY, CHECK (age>18), DEFAULT.
- 6.3.2 NOT NULL: student_name must have a value, else record not created.
- Remember (p592): unknown value = null; primary key automatically NOT NULL [SQLite: not for non-INTEGER PK -> check
  mistake list]; null + number = null.

## p593-594 (i6-i7) 6.4 Key Field
- Key field: identifies records, search, relationships among files; unique. Example table ID/Salary
  (Cam-01 5100, Cam-02 6500, Cam-03 7300).
- 3 types: Primary, Composite Primary, Foreign.
- Primary key: column(s) uniquely identifying each row; student_id. Characteristics: identify each row; table
  cannot have more than one PK; no duplicate/NULL; after relation PK cannot be changed [mistake 11]; accuracy,
  relationships. Example table Result: Student's Name/Roll No (PK)/Obtained Marks: Riyad 10 850, Nisa 20 820,
  Niha 30 800.
- Composite PK: Student result table Academic Year/Group/Roll No/Student Name/Marks/Section: 2013-14 Science 01
  Real 813 First; 2013-14 Humanities 01 Rasel 809 First; 2014-15 Business Studies 01 Rayan 756 First.
  Roll alone not PK (groups share rolls): Group+Roll. [Note: with the year column too, Group+Roll repeats across
  years in general; the book's rows happen to work. Composite should be Year+Group+Roll -> note, not a mistake]
- Foreign key: PK of one table used in another; first = parent/reference/master, second = child/details table.
  Characteristics: must reference PK or unique key; value must exist in referenced key; duplicate or NULL allowed.
  Figure: Student Information (Roll PK, Name, Section: 01 Real C, 02 Rasel B, 03 Rayan C) and Result
  (Reg No, Roll FK, Obtained Marks: 012345 01 800, 012346 02 750, 012347 03 850).
- Know That: unique key: value once; table can have many unique keys but one PK; unique may be NULL, PK not.
- Remember (p594): PK of citizen database = NID [GST 20-21]; PK can be Mobile No. [D.B.17; R.B.16]; field to relate
  files = key field; key relating one table to another = foreign key.
- Individual work: uses of primary and foreign key.

## p595 (i8) Lesson 5-6, 6.5 Database Relation
- Relation = logical relationship between records of tables; combine data, reduce redundancy.
- Importance: data integrity; reduction of redundancy (store once, refer); easier querying/reporting; efficiency.
- Conditions: 1 at least one common field, same data type, size and format; 2 at least one table has a PK.
- Know That Q1: common field names need not be the same (easier if same). Q2: type/size must match because the
  master PK data is put in the child FK; larger size or other type will not fit.
  [Slide says names must be the same: textbook says no -> follow textbook, note the slide is stricter.]

## p596-597 (i9-i10) 6.6 Types of Database Relation
- Three types: (i) 1:1, (ii) 1:M or M:1, (iii) M:M.
- 1:1: one record to one record; PK related to PK. Teacher (Teacher_ID PK, Teachers_Name: T0001 Shakil, T0002
  Tanvir, T0003 Nawreen, T0004 Badhan) and Course (Teacher_ID PK, Course_ID, Course_Title, Credit: T0001 C0001
  Physics 3; T0002 C0002 Mathematics 3; T0003 C0003 English 3; T0004 C0004 Biology 3).
- 1:M: one record to many; PK -> FK. Teacher (T0001 Shakil, T0002 Tanvir, T0003 Razzak, T0004 Badhan); Course
  (Course_ID, Course_Title, Credit, Teacher_ID FK: C0001 Physics 3 T0001; C0002 Mathematics 3 T0001; C0003
  English 3 T0003; C0004 Biology 3 T0004). [T0002 teaches nothing: fine.] (Name T0003 differs Nawreen/Razzak:
  minor inconsistency, use one name.)
- M:1: opposite of 1:M; FK -> PK. Teacher (Teacher_ID PK, Teacher_Name, Course_ID FK: T0001 Shakil C0001, T0002
  Tanvir C0002, T0003 Razzak C0001, T0004 Badhan C0004) and Course (C0001 Physics .. C0004 Biology, Credit 3).
- M:M: needs two FKs, so at least 3 tables; junction table holds both PKs as FKs; two 1:M make M:M.
  Teacher (T0001 Towhid, T0002 Anis, T0003 Polash, T0004 Rokon), Course (C0001 Physics, C0002 Mathematics,
  C0003 English, C0004 Biology), Class_Routine (Teacher_ID FK, Course_ID FK, Day, Time: T0001 C0002 Sun
  10.00-11.00; T0001 C0004 Mon 11.00-12.00; T0002 C0001 Sun 11.00-12.00; T0004 C0001 Mon 10.00-11.00).
- Know That: degree of relationship = number of tables: degree 1 unary, 2 binary, 3 ternary.

## p598 (i11) Remember; Lesson 7-9, 6.7 SQL
- Remember: one record to many = 1:M [Ctg.B,17]; FK-PK relation = Many to One [Dj.B,17]; M:M uses junction table
  [Ctg.B,19]; many records to many records = M:M.
- Group work: Student (Student_id, name, roll, class_name), Result (Student_id, subject_name, marks): which relation.
- 6.7 SQL: Structured Query Language. 1970 Codd relational model; 1974 IBM: SEQUEL (Structured English Query
  Language), renamed SQL; commercial 1979. Creates/modifies/deletes objects (tables, views, indexes, sequences);
  insert/update/delete records; access control; consistency. Figure: working process (User -> SQL commands ->
  Database -> information -> results -> user).
- Know That: SQL domain-specific vs general-purpose (Python, Java, C++: procedural/OOP); SQL declarative (what,
  not how), general = imperative; SQL runs on DB server, programs client or server; easy for non-programmers.

## p599 (i12) 6.8 Main Functions of SQL
- 4 types: DDL (create database, tables, modify structure, rename, delete tables, remove all records: CREATE
  DATABASE, CREATE TABLE, ALTER TABLE, DROP TABLE); DML (insert, modify, delete, retrieve, sort: INSERT INTO,
  UPDATE, DELETE FROM, SELECT most used); DCL (GRANT, REVOKE); TCL (transactions as one unit: COMMIT, ROLLBACK,
  SAVEPOINT).
- Remember: SQL full form [D.U.2024-25; B.B.17; R.B.16]; commercial 1979; SQL 4 types; ALTER TABLE modifies
  structure; INSERT adds record [D.B.19]; a DML command = Select [Ctg.B.C.B.19]; retrieve = Select; cancel
  privileges = Revoke.
- 6.9 Operator, Operand, Expression: operators + - / ++ -- <> <= >= ; operand holds data; expression
  avg=(a+b)/2: avg,a,b operands; =,+,/ operators; 2 constant. [++ and -- are not SQL operators -> mistake 9]

## p600-601 (i13-i14) operator tables, necessity of SQL
- Arithmetic table: + addition, - subtraction, * multiplication, / division, \ "Unrivaled Share", ^ exponent,
  Mod "Reminder", () group expression. [\ ^ Mod are Access/VB, not SQLite: SQLite uses % ; no ^ -> add to 9]
- Comparison (relational) table: = > >= < <= <> , between...and (ranges).
- Concatenation: & ; also + . Final_string = string1 & string2. [SQLite: || ; & is bitwise AND, + is numeric]
- Logical: and, not, or, () group, "!" fulfill condition [! is not an SQL logical operator -> add to 9].
- Like: * (Access) / % (SQL) any characters; ? (Access) / _ (SQL) one character.
- Misc: IN equal to listed values; IS "to set Null value" [tests: mistake 9].
- Literal: value used as constant.
- Necessity/advantages: standard language; data access & management; complex queries (join, filter);
  high performance; widespread use.
- Remember (p601): concatenation operator; "In SQL concatenation operator is &" [mistake 9]; operator; arithmetic.
- Individual work: differences between DDL, DML, DCL.

## p601 (i14) Lesson 10-13, 6.10 Creating Database, 6.10.1 SQLite
- RDBMS most used; Oracle, Access, SQLite popular; SQLite free open-source, user friendly, in browsers, OS, mobile,
  web apps. Download sqlite.org/download.html (command line); DB Browser for SQLite (GUI) sqlitebrowser.org/dl/.
- Install procedure: 1 open browser; 2 go to sqlitebrowser.org/dl ...

## p602-604 (i15-i17) Install DB Browser; GUI menus; 6.11 Creating New Database
- Steps 3-12: latest release 3.12.0 Windows, 32/64-bit standard installer; double-click installer, security
  warning Run; Welcome Next; End-User License Agreement tick "I accept" Next; Shortcuts: tick Desktop, Program Menu
  for DB Browser (SQLite), Next; Custom Setup Next unchanged; Ready to install: Install; Installing; Completed:
  Finish; restart, double-click DB Browser (SQLite) desktop icon. Figures 1-9 screenshots.
- DB Browser = high-quality visual open-source tool for SQLite.
- Menus: File (New Database, New In-Memory Database, Open, Attach, Close Database, Open Project, Project Save as,
  Save Project, Save all Ctrl+Shift+S at the end); Edit (Create Table, Modify Table, Delete Table, Create Index);
  View (Edit Database Cell, Browse Data, Execute SQL, Edit Program, Database Structure, Project Toolbar, DB Schema;
  Browse Data to view, Edit Database Cell to update, Execute SQL to run); Tools (Compact Database, Load Extension,
  Integrity Check, Quick Integrity Check, Foreign Key-check); Help (What's this?, Website, Wiki).
  [Real DB Browser: Create/Modify/Delete Table and Create Index are on the Edit menu; "Write Changes" Ctrl+S saves.
  Keep book's list; check on the real program not possible here.]
- Creating DB in SQL: two steps: create database, then tables.
- 6.11: CREATE DATABASE database_name; Example CREATE DATABASE SchoolDB; [mistake 1: not SQLite]

## p605-607 (i18-i20) USE; 6.12 Use of Query; 6.13 Data Type
- Selecting a database: USE database_name; USE SchoolDB; [mistake 1]
- Remember (p605): most popular open-source software for learning databases = SQLite; menu to create/open DB =
  File menu.
- 6.12 Use of Query / Creating new database: New Database, choose file name, save School.db (save dialog figure,
  types *.db *.sqlite *.sqlite3 *.db3).
- Creating a new table: Database Structure > Create Table > Edit Table Definition dialog; SQL generated
  automatically. Student: ID, Name, Roll, Class, DOB. Dialog figure: ID INTEGER NN PK; Name TEXT NN; Roll
  INTEGER; Class INTEGER; DOB TEXT; generated CREATE TABLE "Student" ("ID" INTEGER NOT NULL, "Name" TEXT NOT NULL,
  "Roll" INTEGER, "Class" INTEGER, "DOB" TEXT, PRIMARY KEY("ID"));
- Checkboxes: NN not null (input required); PK; AI auto increment (+1); U unique (unique index). [Also Default
  column in dialog.]
- Remember (p606): first click New Database; auto increment increases the value of the field.
- 6.13 Data types (DB Browser): TEXT (characters, numbers, symbols, size not fixed, no maths); INTEGER (whole
  number, maths possible but not always needed e.g. Roll, ID; 2, 4 or 8 bytes [SQLite actually 1-8 bytes as
  needed: minor, note only]); REAL (fractions, 8 bytes); BLOB (any data, images in binary).
- Remember (p607, Access types from board Qs): large type = Memo [GST 2020-21]; Date of Admission = 8 bytes
  [Ctg.B.2019]; image = OLE Object [R.B.2019]; Text max 255 chars [Ctg.B.2017]; salary = Currency [Madrasah B.2018];
  Name = Text [R.B.2016].
- Individual work: table Personal info with Text, Integer, Real.

## p607 (i20) Lesson 14-17, 6.14 Modifying a table, 6.14.1 Rename column, add column (GUI)
- Open school.db; select table, Modify Table; Edit Table Definition; double-click column name, type new, OK.
  Add button adds a column.

## p608-610 (i21-i23) 6.14.2 Inserting data and reading it; 6.15 Alternative ways to add rows
- Figures: Database Structure tab, Modify Table; Edit table definition with Add (ID AI ticked: PRIMARY KEY("ID"
  AUTOINCREMENT)), Name column renamed.
- Syntax: INSERT INTO TableName(ColumnName1, ColumnName2, ..., ColumnNameN) VALUES(Value1, Value1, Value1, ...,
  ValueN); [typo Value1 thrice: write Value2, Value3]
- Five INSERTs on Execute SQL tab: (9001,'Md. Aminul Islam',1,9,'02/04/2005'), (6005,'Md. Saiful Islam',12,6,
  '13/06/2008'), (10012,'Mostafa Omar',45,10,'27/11/2004'), (3015,'FatemaRaka',2,3,'22/07/2011'),
  (6054,'SayedaSharmin',8,6,'07/09/2007'). [Code has no space in FatemaRaka/SayedaSharmin; screenshot shows a
  space: school.sql uses the spaced names; note only.]
- Execution finished without errors; Browse Data shows rows in ID order (3015, 6005, 6054, 9001, 10012) because
  INTEGER PRIMARY KEY = rowid.
- 6.15: Browse Data, choose table, "Insert a new record in the current table" button: new row with NULL in each
  column (screenshot shows ID 10013 auto), type values, File > Save All. (Text says "section column": Student has
  none, minor.)
- SELECT * FROM Student; in Execute SQL: 5 rows returned. Remember: * shows all columns; name columns to see a
  few.

## p611-613 (i24-i26) SELECT with conditions; change; join
- SELECT * FROM Student WHERE Class=6; -> 6005, 6054 (2 rows).
- Specific columns: no *, comma between: SELECT name FROM Student; SELECT name, roll FROM Student; (screenshots
  say 6 rows: includes the NULL row added in 6.15).
- AND/OR: SELECT * FROM Student WHERE class=6 AND ID>6050 -> 6054; WHERE class<>9 AND Roll>10 -> 6005, 10012;
  WHERE class=9 OR Class=10 -> 9001, 10012.
- Change in the data table (insert, remove, update): INSERT INTO Student (ID,Name,Roll,Class,DOB) VALUES (9007,
  'TahminaMrridul',5,9,'21/12/2005'); [spelling: Mrridul in book; we used 'Tahmina Mridul'. -> use book's?]
  DELETE FROM Student WHERE ID=6005 AND Class=6;
  UPDATE Student SET DOB='18/01/2012' WHERE ID=3015 AND Class=3;
- Join Table: more than one table; join reads from 2+ tables; at least two tables; relation created through
  joining. CREATE TABLE Result (ID INTEGER NOT NULL, Roll INTEGER NOT NULL, Subject TEXT NOT NULL, Marks REAL,
  PRIMARY KEY (ID, Roll, Subject)); "relation created using ID and Roll" (no FOREIGN KEY declared in the book;
  school.sql adds REFERENCES Student(ID): say so) -> One to Many Student-Result.
  INSERT INTO Result (ID,Roll,Subject,Marks) VALUES (9001,1,'Math',83), (9001,1,'Physics',78.5),
  (6054,12,'Chemistry',75), (10012,45,'Math',64), (3015,1,'English',88), (6054,8,'Bangla',77);
  [mistake 8: 6054 roll 12, 3015 roll 1]

## p614-616 (i27-i29) join result; 6.16 Creating a new table in SQL; ALTER; DROP; 6.17 DML
- SELECT Student.ID, Student.Roll, Name, Subject, Marks From Student, Result WHERE Student.ID=Result.ID
  -> 6 rows; ID, Roll, Name from Student, Subject, Marks from Result. Screenshot: 9001 1 Aminul Math 83.0;
  9001 1 Physics 78.5; 6054 8 Sayeda Chemistry 75.0; 10012 45 Math 64.0; 3015 2 Fatema English 88.0; 6054 8 Bangla
  77.0 (Student.Roll shown, so the Result roll mistakes are hidden here).
- 6.16 CREATE TABLE table_name (column_name_1 datatype(size), ..., column_name_n datatype(size));
  Example CREATE TABLE Students_Information (ID Number primary key, Name Text(20), Fathers_Name Text(20),
  Mothers_name Text(20), District Text(20), Group Text(10), Tution_Fees Number, ); [mistake 2]
- CREATE TABLE newtablename (newcol1, newcol2, ...) AS SELECT oldcol1, ... FROM oldtablename;
  Example student_info (ID, Name, Group, Tution_Fees) AS SELECT ... FROM students_information; [mistake 6; also
  Group reserved]
- Change Table Name: RENAME Old TO New; RENAME Students_infoToStudents; [mistake 3; also missing spaces;
  Students_info never created (it was student_info)]
- Update Table: change of structure: add field, remove field, change type/size: ALTER.
- Add new field: "ADD command is used for adding new records" [mistake 5]. ALTER TABLE TableName ADD
  (NewColumnName1 DataType(size), NewColumnName2 DataType(size)); [SQLite: one column per ADD, no brackets:
  add to mistake 5/4 entry] Example ALTER TABLE students_Info ADD Fathersname text(25);
- Changing data type and size: "MODIFY ... for changing the field name or field size" [MODIFY changes type/size,
  not name]; ALTER TABLE TableName MODIFY (ColumnName NewDataType(NewSize)); Example ALTER TABLE
  Students_Information MODIFY localaddress memo (50); [mistake 4; localaddress was never added: Fathersname was]
- Delete field: ALTER TABLE TableName DROP ColumnName; Example DROP localaddress; [SQLite: DROP COLUMN (since
  3.35, DROP alone works? check run)]
- Delete table: DROP TABLE TableName; DROP TABLE Students_Information;
- 6.17 DML: insert, modify, delete, retrieve, "indexing and sorting" [mistake 10]. Table SELECT, INSERT, UPDATE,
  DELETE.
- Individual work: CREATE TABLE result (ID, Roll, Subject, Marks), then INSERT a record.

## p617-619 (i30-i32) Lesson 18-19, 6.18 INSERT, UPDATE, DELETE, TRUNCATE; 6.19 SELECT
- INSERT INTO tablename(col1, col2, col3, ...) VALUES(Value1, Value2, Value3, ...); Example INSERT into
  Students_Information (ID,Name,Fathers_Name,Mothers_name,District,Section,Tuition_Fees,Class_start_date)
  values(3,'Real','Dabirul','Rebeka',"Dinajpur"," Science",13000,"01/07/2013"); [mistake 7: Section and
  Class_start_date not in the table; Tuition_Fees vs Tution_Fees; double quotes] Result row shows Group column.
- Multiple rows: VALUES(...), (...), (...);
- Note: text/character in single quotes, numbers without.
- UPDATE tablename SET col1 = expression, col2 = expression, ... WHERE colname = expression; Example: "name should
  be Polash instead of Anis" then SET name = "Anis" WHERE name = "Polash"; [NEW MISTAKE 13: reversed; double quotes]
- DELETE FROM tablename; (all) / DELETE FROM tablename WHERE search condition; DELETE FROM Students_Information;
  DELETE ... WHERE Name = "Anis";
- Know That TRUNCATE: DELETE is DML, TRUNCATE is DDL, faster without WHERE; definition stays; TRUNCATE TABLE
  Students_Information; [NEW MISTAKE 14: SQLite has no TRUNCATE; DELETE FROM t; without WHERE is its truncate
  optimisation. Check run.]
- 6.19 SELECT: data retrieval = bringing out data stored in a table; works on projection (some columns) and
  restriction (specific rows). Clauses SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY. Syntax SELECT col1, ...
  FROM table1, table2 ... WHERE condition1, condition2 [conditions joined by AND/OR, not commas: minor] GROUP BY
  ... HAVING ... ORDER BY col1 [sort order], ...
- Students_Information rows: 3 Real Dabirul Rebeka Dinajpur Science 13000 01/07/2013; 4 Nasib Rahim Amena Dinajpur
  Humanities 8000 01/07/2013; 5 Ahnaf Karim Jannat Dhaka Business 15000 01/07/2013.
- Queries: SELECT* FROM ...; SELECT Name, Fathers_Name, Mothers_name, District; Name, Fathers_name, Tution_Fees*50;
  *100 WHERE Tution_Fees>=8000 AND Tution_Fees<=15000 / BETWEEN 8000 AND 15000; NOT BETWEEN; District='Dinajpur' OR
  District='Dhaka' / IN ('Dinajpur','Dhaka'); NOT IN; named Real or Ahnaf ...

## p620-622 (i33-i35) more SELECT; Remember; Lesson 20-21, 6.20 Security; 6.21 Encryption
- (cont.) WHERE Name IN ('Real','Ahnaf'); NOT IN ('Nasib','Ahnaf'); LIKE 'Ah%'; LIKE '_e%' OR LIKE '_a%';
  SELECT Group, SUM(Tution_Fees) ... GROUP BY Group; GROUP BY Group HAVING Group='Humanities' OR Group='Science';
  SELECT Group, AVG(Tution_Fees) WHERE Group='Humanities' OR Group='Science' GROUP BY Group HAVING
  AVG(Tution_Fees)>10000; GROUP BY Group ORDER BY Group ASC; WHERE (3 groups) GROUP BY Group HAVING AVG>12000
  ORDER BY Group DESC.  [Group unquoted in every query: SQLite syntax error -> part of mistake 2; write "Group" or
  rename the column]
- Remember (p621): create table = Create query; delete table = DROP query; rename = RENAME query [mistake 3];
  retrieve = Select; all data = Select* [G.S.T 2020-21]; update = Update; insert = Insert.
- Individual work: Student table (student_name, Roll, GPA, Section, Fee, Result) 5 students by SQL; add one,
  delete one.
- 6.20 Security: protect from unauthorized access, misuse, modification, destruction, theft. Objectives:
  confidentiality, integrity, availability. Components: access control (roles: SELECT not INSERT/UPDATE/DELETE),
  authentication (password, biometrics, MFA), encryption (stored and in transmission), auditing and monitoring,
  backup and recovery, network security (firewall, IDS), data masking and reduction. Importance: protection of
  sensitive information, legal/regulatory compliance, business continuity, customer trust.
- 6.21 Encryption: transform data before sending; readable -> not readable; confidentiality; receiver decrypts;
  decryption = back to original.

## p623-625 (i36-i38) Encryption cont.; Lesson 22-23, 6.22 Characteristics of RDBMS; 6.23 Uses
- History: Julius Caesar letters; WW1/WW2 mathematicians. Cryptography = science of encryption/decryption
  (maths, computer science, statistics).
- Four components: plaintext (readable before), ciphertext (after), encryption algorithm (formula both ways),
  key (secret code). Caesar shift 3 alphabet strip figure; ADNAN JAAMI -> DGQDQ MDDPL (checked: correct).
  Screenshot of an encryption dialog (DES, RC4 ...).
- Purpose: interceptor cannot read; decryption key needed.
- Two types: 1 Symmetric (same key both; adv fast, efficient; disadv key distribution; AES, DES; figure Hello World
  -> encryption -> ciphertext -> decryption, shared secret key). 2 Asymmetric (public key encrypts, private key
  decrypts, receiver only; adv less risk in key distribution; disadv slower; RSA, ECC; figure). Stray sentence
  "method that uses a block cipher of 128 bits, very safe" [mistake 12: describes AES].
- Remember (p624): to secure data = data encryption [R.U.2020-21]; converting main format to another =
  encryption [All Board 2018]; needed in data security [S.B.2016]; human-readable main message = plain text
  [C.B.2016]; currently database encryption 2 types; not a part of data encryption = parity bit [S.B.2017].
- Individual work: why is database encryption important.
- 6.22 RDBMS characteristics: 1 table-based structure; 2 defined schema (name, type, size before storing);
  3 data relationships (PK/FK, less redundancy); 4 data integrity (constraints); 5 ACID (atomicity, consistency,
  isolation, durability); 6 uses SQL; 7 indexing (like a book's table of contents); 8 scalability (vertical: more
  RAM/CPU; some horizontal); 9 security (authentication, authorization, access control); 10 backup and recovery.
- 6.23 Uses of RDBMS: 1 business data management (retail stock); 2 ERP (SAP, Oracle ERP, Microsoft Dynamics) ...

## p626-628 (i39-i41) uses cont.; Lesson 24-25, 6.24 Corporate Database; 6.25 Government
- Uses cont.: 3 e-commerce (Amazon, Daraz; customer ID, product ID, order date in different tables); 4 CRM
  (Salesforce); 5 financial systems (deposit/withdrawal recorded); 6 education (admission, results, progress);
  7 healthcare (EMR: diagnoses, prescriptions); 8 government & public services (Bangladesh NID database, online
  passport).
- Why RDBMS popular: data integrity, ACID, SQL support, structured data, widespread support.
- Remember (p626): RDBMS full form; relationships among tables = RDBMS; RDBMS uses queries or SQL.
- Individual work: advantages of RDBMS.
- 6.24 Corporate database: centrally managed, integrated repository for departments of a large organization;
  framework to collect, store, manage, analyse. Objectives: consolidate in one place; integrate departments (Sales,
  Marketing, HR, Accounting, Production); accuracy/consistency/security; decision making.
  Features: large scale (TB, PB); complex structure; integrated data (customer info shared by sales and service);
  high availability 24/7; security (access control, encryption, auditing); scalability; performance; data
  integrity; backup and recovery.
  Technologies: RDBMS (Oracle, SQL Server, IBM Db2, PostgreSQL, MySQL); NoSQL (MongoDB, Cassandra); data warehouses
  (historical analysis: Amazon Redshift, Google BigQuery, Snowflake); data lakes (raw data, many formats).
- Necessity: decision making; operational efficiency; customer relationships; competitive advantage (analytics);
  control and compliance.
- 6.25 Government: sectors (citizen info, revenue, health, education, law enforcement, welfare). Reasons:
  increasing efficiency (passport, tax filing, birth/death registration); transparency & accountability (records of
  who accesses; project funds); improving service delivery (NID, electricity bills, admissions; services.portal.gov.bd);
  informed decision making (census, health data); data integrity & consistency (PK/FK); security (authentication,
  access control, encryption) ...

## p629-630 (i42-i43) Government cont.; Glossary
- Enhancing collaboration (departments exchange information).
- Challenges: lack of skilled personnel; infrastructure (hardware, network, power); data governance (policies,
  standards); compatibility with legacy systems (migration); cybersecurity risks; funding.
- Bangladesh examples: NID; passport; land record; healthcare; educational institution; tax and revenue; public
  grievance redressal (National Information Portal).
- Remember (p629): central DB for departments of large organization = corporate database; Amazon Redshift,
  Snowflake = data warehouses; NID, passport, land records = government institution databases; taxpayer and
  revenue information managed through databases.
- Individual work: six benefits governments gain from databases.
- Glossary (p630): database, relational database, primary key, foreign key, composite primary key, DBMS
  (create, modify, store, control, manage), RDBMS, query (find information by conditions), query language, SQLite,
  SQL, sorting ("with the help of SORT commands" [no SORT command in SQL: ORDER BY; minor]), database relation,
  data security, encryption.

## p642 (i44) MCQ answers 1-163 (questions pp.631-641 missing from the scan); Short and Creative Questions
- Short Qs: 1 Not Null vs Null; 2 why PK and FK are not the same; 3 advantages and disadvantages of DBMS [not in
  textbook text: add from Mahbubur]; 4 why correct data type matters; 5 which DB type is convenient for multiple
  tables (relational); 6 why query used; 7 query statements for creating a table and renaming it; 8 DML and DDL
  statements; 9 how SQL retrieves data; 10 purpose and characteristics of sorting [not in textbook text: add];
  11 conditions for relationship; 12 relation when FK linked with PK (many to one / one to many); 13 why encryption
  important.
- CQ1 [D.B.19]: Table-1 (Roll, Name, Date of Birth, Class, Group: 101 AMAN 02/02/03 ELEVEN HUM.; 102 RANA 05/04/02;
  103 RUPA 12/02/04; 104 MINA 14/03/04; 105 HIMU 05/02/03; all ELEVEN HUM.) Table-2 (Roll, F.Name, ADDRESS, GPA:
  101 ASAD DHAKA 4.5; 102 RAFIQ KHULNA 4.6; 103 HAFIZ KUSHTIA 5.0; 104 HASSAN DHAKA 4.8; 105 SAKIB DHAKA 4.9).
  a composite primary key; b "encryption is a valid method for data security" explain; c data types of table-1;
  d is a relationship possible between the tables (yes: Roll common, PK in both: 1:1).

## p643-645 (i45-i47) Creative Questions 2-16 (data kept for the practice section)
- CQ2 [Dj.B.19] table ID, Salary, J-date, Photo (empty): a database; b why indexing; c data types of last three
  (Currency/Real, Date/Time/Text, OLE/BLOB); d SQL to create the table.
- CQ3 [D.B., Dj.B., S.B., J.B. 18] Teacher's Table (TID, TName, Subject: 101 Mr. Monir English; 102 Mr. Niloy ICT;
  103 Mr. Nur Biology); Routine Table (TID, Group, Time: 101 Science 10:00; 101 Humanities 10:45; 102 Science 10:45;
  102 B. Studies 10:00; 103 Scie[n]ce 11:30): a cipher text; b explain "Select Roll, Name From Students,";
  c data types of Teacher table; d relation type (1:M).
- CQ4 [R.B., C.B., Ctg.B., B.B. 18] Figure-1 (Name, Roll, DOB, Tution fee: R 1011 05/01/2002 3500/-; S 1012
  07/02/2001 4200/-; P 1013 09/05/2003 3700/-; J 1014 10/12/2003 4000/-); Figure-2 (Roll, Subject, Number, GPA:
  1011 ICT 70 A; 1012 ICT 85 A+; 1013 ICT 90 A+; 1014 ICT 75 A): a query language; b secrecy is main way for data
  security; c joining mechanism of address field between Roll and DOB (sic); d relation type (1:1).
- CQ5 [J.B.17] Table-1 (Roll No, Name, ICT Marks: 1 Shaheed 70; 2 Kabir 65; 3 Tarek 71); Table-2 (Roll No, Father's
  Name, Address, DoB: 1 M Islam Dhaka 12/11/99; 2 Abul Rajshahi 12/12/99; 3 Ahmad Khulna 13/12/99): a database;
  b "database index file updates automatically" explain; c data types of 1st, 2nd, 4th fields; d relation possible.
- CQ6 Prime bank DBMS figure: DBMS - internal network - firewall - DMZ (server) - firewall - Internet; analyst
  Anisuzzaman changes data format for security: a database relationship; b why outsiders can't breach (firewall);
  c which database used (corporate/centralised?); d importance of encryption.
- CQ7 Shohan sir homework: Classroll, Name, FourthSubject, TuitionFees; Classroll PK; Name required (NOT NULL);
  FourthSubject Lookup Wizard (Computer, Mathematics, Biology); TuitionFees only 1000 to 2000 (validation/CHECK):
  a query; b importance of PK in relations; c process to create the table; d role of the conditions.
- CQ8 Student_info (Roll, Name: 1 Mizanur Rahman; 10 Mosharraf Hossain; 2 Tahmid Rafi); result (Roll, Subject,
  Marks: 1 Bangla 79.0, 1 English 76.0, 1 Mathematics 74.0, 10 Bangla 82.0, 10 English 70.0, 10 Mathematics 98.0,
  2 Bangla 75.0, 2 English 80.0, 2 Mathematics 100.0): a how many categories of database (relational, NoSQL);
  b DML; c query to sort Marks asc and desc; d query showing result with name of roll 1 from two tables (join).
- CQ9 student (Name, class, roll, section: Mizanur 9 3 morning; Mosharraf 9 4 morning; David 9 2 morning; Porimal
  8 2 day; Bazlur 8 1 day; Sourav 9 1 day; Tamanna 10 1 morning; Tahmid 10 1 day): a command to delete a table;
  b auto increment; c not class nine and morning section; d class 8, 9 or 10 and delete Bazlur.
- CQ10 BSMMU plasma, patient (name, gender, age, blood, contact: Zahid Male 45 O+ 02918205; Sabina Female 50 B+
  02918305; Malek Male 60 AB+ 02918504; Rahim Male 35 O+ 02918702; Anika Male 25 O+ 02918901): a declarative
  programming language; b SQL vs general-purpose; c update Anika's gender to Female; d patients with O+.
- CQ11 DMCH patient_covid19 (name, age, address, mobile, blood group, test result): a Null value; b DDL; c SQLite
  command to create the table; d insert two patients.
- CQ12 Product (Product-code, Product-Name: 01 Book; 02 Pencil; 03 Eraser); Inventory (Product-code, Quantity: 01
  10; 02 3; 03 3): a foreign key; b plain vs cipher text; c keys used and difference; d relation and SQL showing
  product name and code where quantity < 10.
- CQ13 student_info / result (same as CQ8): a SQLite; b DML; c relation type (1:M); d result of roll 1.
- CQ14 (ID, Name, District, Designation, Salary: 701 Ratul Sylhet Lecturer 20000; 702 Rana Dhaka Officer 10000;
  703 Tanjil Sylhet Accountent 13000): a composite PK; b easy to add record; c relation with a table of yours;
  d district Sylhet, print Name, District, Salary sorted.
- CQ15 (ID, Name, Designation, B_Date, Salary: 1001 Anika Azad Manager 5/28/1980 40000.00; 1002 Shafin Hasn Officer
  12/31/1978 25000.00; 1003 Abrar Azad Accountant 3/13/1970 50000.00; 1004 Kamal Ahmed Executive 5/15/1975
  22000.00; 1005 Jewal Rana Officer 12/23/1982 26000.00; 1006 Ratan Sarker Officer 12/23/1980 25000.00): a data;
  b why appropriate data types; c fields, records, values, data types of Designation and Salary; d designation of
  salary 30,000-55,000 ordered by name.
- CQ16 election commission voter file (name, father's name, age, religion, DOB, birth place) and statistics file
  (name, age, DOB) ...
  (cont. p646) a SQL; b PK and FK not the same; c data types of the file; d relation between the two files.
- Combined CQs E1 (ch3+6: SL, Roll, Registration, Name, Subject, Marks: 1 1 1001 Sumaiya Bangla 90; 2 2 1002 Jafrin
  Bangla 95; 3 3 1003 Fuad Bangla 85; 4 1 1001 Sumaiya English 95): attribute; indexing more advantageous than
  sorting; which field as PK (SL, or Registration+Subject composite); E2 (ch4+6: Tracking No/Product Name 101 RAM,
  102 Hard Disk, 103 Printer; Tracking No/Manufacturer/Price 101 Twin Mos 1500, 103 HP 3500, 102 Samsung 5000):
  domain name, encrypt, HTML table, relation use (1:1); E3 (ch3+6: Roll, Name, DOB, Signature, Website, obtain
  Mark: 1 Rahi 10-10-2000 www.abc.com 80; 2 Mahi 12-12-2001 www.bcs.com 85; 3 Niama (no DOB) www.bcs.com 90):
  corporate database; data types of DOB (Date), Signature (OLE/BLOB), Website (Hyperlink/Text).

## p646-647 (i48-i49) Knowledge and Comprehension questions (topics that must be answerable from the notes)
- Knowledge: entity [Madrasah B.19]; database [Dj.B.19; J.B.17; D.B., C.B.16]; record [Ctg.B.17,16]; data;
  relational database; table; field; RAM; table attribute; entity set; not null; null; DBMS [C.B.19]; full form
  DBMS; query language [D.B.16; R., C., Ctg., B.B.2018]; SQL [S., B.B.17; J.B.16]; query [S.B.16]; full forms DML,
  DDL, DCL; SQL operator; SQLite; composite PK [D.B.19]; junction table [S.B.19]; database relationship; key field;
  types of key fields; PK; FK; 1:1; 1:M; M:M; relationship degree; SQLite; data type; text, integer, BLOB types;
  corporate database [B.B.19]; full form CRM; cipher text [D.B.18; Ctg.B.19]; data encryption [D., C.B.17;
  R.B.16,17]; database security; DATA CORRUPTION [not defined in textbook: add]; plain text.
- Comprehension: 1 primary vs secondary memory; 2 "short null" (not null) vs null [Madrasah B.19]; 3 role of the
  supreme authority of a database = DATABASE ADMINISTRATOR [D.B.17; not in textbook: add]; 4 database type for NID
  [R.B.16] (government/centralised/corporate); 5 data vs information; 6 field vs record; 7 functions of a DBMS;
  8 COMPONENTS OF A DBMS [add]; 9 image data type (OLE/BLOB) [B.B.19]; 10 Lookup Wizard data must be specific
  [S.B.19]; 11 Memo [D.B.16]; 12 why appropriate data type; 13 BOOLEAN type; 14 CURRENCY type; 15 explain "SELECT
  Roll, Name FROM Student" [D., Dj., S., J.B.18]; 16 why SQL is the tool of database [R.B.17]; 17 a main function of
  a query command; 18 SQL is a collection of statements; 19 PK vs FK; 20 PK characteristics; 21 FK characteristics;
  22 composite key and PK; 23 main condition for relation [C.B.16; R.B.19]; 24 why PK and FK same data type
  [S.B.16]; 25 role of PK in relationships; 26 1:1 meaning; 27 why PK can't be changed after relation [C.B.19]
  (keep the board answer, flag the overstatement: mistake 11); 28 PK and FK not same [J.B.16; Ctg.B.19]; 29 why
  composite PK; 30 when two tables need the same PK field [S.B.16] (1:1); 31 database used by large financial
  institutions [Dj.B.17; J.B.19] (corporate/distributed); 32 encryption effective [D.B.19]; 33 confidentiality main
  tool [R., C., Ctg., B.B.18]; 34 why encryption needed [Ctg.B.17]; 35 methods of data protection [Ctg.B.16];
  36 encryption necessary to maintain data integrity.

## Summary of gaps the notes must fill (not explained in the textbook body, asked in board questions)
- DBMS disadvantages; database administrator (supreme authority); DBMS components; data corruption; data vs
  information; sorting (purpose, characteristics) and indexing (index file updates automatically; indexing vs
  sorting); Access data types Memo, Currency, OLE, Hyperlink, Lookup Wizard, Yes/No (Boolean), Date 8 bytes,
  Text 255; validation rule (TuitionFees 1000-2000) = CHECK; required = NOT NULL; firewall/DMZ figure;
  methods of data protection; CRM full form (Customer Relationship Management).
