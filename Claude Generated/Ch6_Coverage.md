# Chapter 6 coverage check (for Miad, not part of the student notes)

What this file is for: every heading, Remember/Know That box and board question of the textbook (ICT C6,
pp. 587-630 and 642-647) mapped to where it is in `Chapter6_Database.pdf` (section numbers as built), or
"not included" with the reason. Source log: `_tools/ch6_textbook_log.md`.

Size: 49 pages (the plan estimated 35-45). The extra pages are the real tables: 57 Command boxes,
many with Before/After grids. Theory is about 16 pages.

## 1. Textbook headings

| Textbook | Notes | |
| --- | --- | --- |
| Chapter opener: keywords, lesson plan | 6.1-6.15 | keywords all covered; lesson plan not copied |
| 6.1 Database Management (college story, 5 problems, digital file cabinet) | 6.1 | the 4 parts (tables, records, fields, relationships) are 6.2 and 6.5 |
| What does a DBMS do (store, retrieve, update, delete) | 6.1 | |
| 6.1.1 Computer Memory and File | 6.1.2 | |
| 6.2 Database: meaning, purposes, relational vs NoSQL | 6.1.3 | NoSQL as a table |
| 6.3 Relational Database: header/body, attribute, record, value, entity set, popular RDBs | 6.2 | figure 6.3 |
| 6.3.1 Null Value (4 features), Know That: constraints | 6.2.1, 6.4.2 | |
| 6.3.2 NOT NULL | 6.2.1, 6.4.2 | NOT NULL rule in CREATE TABLE: Commands 6.1, 6.4 (the refusal run is left out, part 7) |
| 6.4 Key Field; primary, composite, foreign; Know That: unique key | 6.4.1 | real refusals: Commands 6.15-6.16 |
| 6.5 Database Relation: importance, conditions; Know That Q1, Q2 | 6.5 | |
| 6.6 Types of relation: 1:1, 1:M, M:1, M:M with junction table | 6.5.1 | the textbook's own teacher/course tables, as relation figures |
| Know That: degree of relationship | 6.5 | |
| 6.7 SQL: history, working figure; Know That: SQL vs general languages | 6.7 | figure 6.4, table 6.11 |
| 6.8 Main functions of SQL: DDL, DML, DCL, TCL | 6.7.1 | figure 6.5 |
| 6.9 Operator, operand, expression; operator tables; literal; necessity of SQL | 6.7, 6.7.2 | operator table 6.13 (the three runs are left out, part 7) |
| 6.10 Creating Database; 6.10.1 SQLite; download, install steps 1-12 | 6.8 | download sites kept; install steps left out (part 7) |
| DB Browser menus (File, Edit, View, Tools, Help) | 6.8 | table 6.14 |
| 6.11 CREATE DATABASE, USE | 6.9.1 | marked "not SQLite" (mistake) |
| 6.12 Use of Query: New Database, Create Table dialog, NN/PK/AI/U | 6.8 | drawn dialog: figure 6.6 |
| 6.13 Data types (TEXT, INTEGER, REAL, BLOB) | 6.3 | table 6.4 |
| 6.14 Modifying a table (GUI); 6.14.1 rename/add column | 6.8, 6.9.4 | GUI steps and the SQL forms |
| 6.14.2 Inserting data and reading it (INSERT syntax, 5 INSERTs, Browse Data) | 6.10.1, 6.2 | the 5 rows are the Student table |
| 6.15 Alternative ways to add rows (Insert a new record button) | 6.8 | |
| SELECT * / columns / WHERE / AND, OR | 6.10.4 | Commands 6.22-6.26 |
| Change in the data table: INSERT, DELETE, UPDATE (9007, 6005, 3015) | 6.10.1-6.10.3 | Commands 6.12, 6.20, 6.17 |
| Join Table: CREATE TABLE Result, its INSERT, the join | 6.9.2, 6.10.6 | Commands 6.2, 6.34 |
| 6.16 CREATE TABLE; CREATE TABLE AS SELECT; RENAME; ALTER ADD/MODIFY/DROP; DROP TABLE | 6.9.2-6.9.5 | |
| 6.17 DML | 6.10 | |
| 6.18 INSERT, UPDATE, DELETE; Know That: TRUNCATE | 6.10.1-6.10.3, 6.9.5 | |
| 6.19 SELECT: projection/restriction, clauses, syntax, the Students_Information queries | 6.10.4, 6.10.5 | every textbook query run (Group quoted) |
| 6.20 Database Security: objectives, components, importance | 6.12 | |
| 6.21 Encryption: history, 4 components, Caesar, purpose, symmetric, asymmetric | 6.13 | figures 6.9-6.11 |
| 6.22 Characteristics of RDBMS (10, ACID) | 6.6 | |
| 6.23 Uses of RDBMS (8); why popular | 6.6 | |
| 6.24 Corporate database: objectives, features, technologies, necessity | 6.14 | |
| 6.25 Government: sectors, reasons, challenges, Bangladesh examples | 6.14.1 | |
| Glossary | the definition boxes | the definitions are not repeated as a glossary |

## 2. Remember and Know That facts (board tags)

| Fact | Notes |
| --- | --- |
| programs in main memory; permanent = secondary; memory 3 types | 6.1.2 |
| database = collection of data; 2 types | 6.1.3 |
| table two parts; MySQL/SQLite/PostgreSQL free; attribute; entity set | 6.2 |
| unknown value = NULL; PK automatically NOT NULL; NULL + number = NULL | 6.2.1, 6.4.1 |
| PK of citizen database = NID [GST 20-21]; PK can be mobile no. [D.B.17; R.B.16] | 6.4.1 |
| field to relate files = key field; key relating tables = foreign key | 6.4.1 |
| 1:M [Ctg.B.17]; FK to PK = M:1 [Dj.B.17]; M:M junction [Ctg.B.19] | 6.5.1 |
| SQL full form [D.U.24-25; B.B.17; R.B.16]; commercial 1979; 4 types; ALTER; INSERT [D.B.19]; SELECT is DML [Ctg.B.C.B.19]; Revoke cancels | 6.7, 6.7.1, 6.12.2 |
| concatenation operator; operator; arithmetic | 6.7.2 (with the mistake box) |
| SQLite most popular open-source; File menu | 6.8 |
| first click New Database; auto increment | 6.8, 6.4.2 |
| Memo [GST 20-21]; Date 8 bytes [Ctg.B.19]; OLE [R.B.19]; Text 255 [Ctg.B.17]; Currency [Mad.B.18]; Name = Text [R.B.16] | 6.3 (Access table) |
| * shows all columns | 6.10.4 |
| create/drop/rename/select/select*/update/insert queries [GST 20-21] | 6.9, 6.10 |
| data encryption [R.U.20-21]; converting format = encryption [All B.18]; plain text [C.B.16]; 2 types; parity bit not encryption [S.B.17] | 6.13 |
| RDBMS full form; relations = RDBMS; RDBMS uses SQL | 6.6 |
| corporate database; Redshift/Snowflake = data warehouses; NID/passport/land = government; tax in databases | 6.14 |

## 3. Short questions (p642)

| Q | Notes |
| --- | --- |
| 1 NULL vs NOT NULL | 6.2.1 |
| 2 why PK and FK are not the same | 6.4.1 |
| 3 advantages and disadvantages of DBMS | 6.6 table 6.10 (gap answer) |
| 4 why the right data type | 6.3 |
| 5 database for many tables (relational) | 6.1.3, 6.2 |
| 6 why a query | 6.7 |
| 7 create a table, rename it | 6.9.2, 6.9.4 |
| 8 DML and DDL statements | 6.7.1, 6.9, 6.10 |
| 9 how SQL retrieves data | 6.7 figure 6.4, 6.10.4 |
| 10 purpose and characteristics of sorting | 6.11 (gap answer) |
| 11 conditions for a relation | 6.5 |
| 12 FK linked with PK | 6.5.1 |
| 13 why encryption | 6.13 |

## 4. Creative questions (pp. 642-646)

| CQ | Notes |
| --- | --- |
| 1 composite key; encryption; data types; 1:1 relation | 6.4.1, 6.13, 6.3, 6.5.1 |
| 2 database; why indexing; Currency/Date/OLE; SQL to create | 6.1.3, 6.11, 6.3; Command 6.50 |
| 3 cipher text; `SELECT Roll, Name FROM Students`; data types; 1:M | 6.13, 6.10.4, 6.3, 6.5.1 (teacher/routine = the 1:M figure) |
| 4 query language; secrecy; join; 1:1 | 6.7, 6.12, 6.10.6, 6.5.1 |
| 5 database; index updates itself; data types; relation | 6.1.3, 6.11, 6.3, 6.5 |
| 6 relationship; firewall; corporate database; encryption | 6.5, 6.12 figure 6.8, 6.14, 6.13 |
| 7 query; PK in relations; create the table; the rules (required, Lookup, validation) | Command 6.4 (the CQ7 table, run), 6.4.2 |
| 8 / 13 database categories; DML; sort; join for roll 1; relation type | 6.1.3, 6.10; Commands 6.39-6.40; relation figure (1:M) |
| 9 delete a table; auto increment; NOT; IN, delete Bazlur | Commands 6.41-6.44; 6.4.2 |
| 10 declarative; SQL vs general; update Anika; O+ | 6.7; Commands 6.37-6.38 |
| 11 NULL; DDL; create table; insert two patients | 6.2.1, 6.7.1; Commands 6.48-6.49 |
| 12 FK; plain vs cipher; keys; join quantity < 10 | 6.4.1, 6.13; relation figure; Command 6.45 |
| 14 composite PK; adding records; relation; Sylhet sorted | 6.4.1, 6.10.1; Command 6.46 |
| 15 data; types; fields/records/values; salary 30-55k by name | 6.1.1, 6.3, 6.2; Command 6.47 |
| 16 SQL; PK vs FK; data types; relation of two files | 6.7, 6.4.1, 6.3, 6.5 |
| E1 attribute; indexing vs sorting; which PK | 6.2, 6.11 table 6.16, 6.4.1 |
| E2 encrypt; relation (1:1) | 6.13, 6.5.1 |
| E3 corporate database; DOB/Signature/Website types | 6.14; 6.3 (Date, OLE/BLOB, Hyperlink) |

## 5. Knowledge and comprehension questions (pp. 646-647)

All knowledge terms are defined in the notes: entity, database, record, data, relational database, table,
field, RAM, attribute, entity set, NOT NULL, NULL, DBMS, query language, SQL, query, DML/DDL/DCL, operator,
SQLite, composite PK, junction table, relationship, key field and kinds, PK, FK, 1:1, 1:M, M:M, degree, data
type, TEXT/INTEGER/BLOB, corporate database, CRM full form (6.6), cipher text, encryption, security, data
corruption (6.12, gap answer), plain text.

Comprehension: 1 memory (6.1.2); 2 NOT NULL vs NULL (6.2.1); 3 database administrator (6.6, gap answer);
4 NID database (6.14.1); 5 data vs information (6.1.1, table 6.1); 6 field vs record (6.2, table 6.3); 7 DBMS functions
(6.6); 8 DBMS components (6.6, gap answer); 9 image type (6.3); 10 Lookup Wizard (6.3); 11 Memo (6.3); 12 right
data type (6.3); 13 Boolean (6.1.1 figure, 6.3); 14 Currency (6.3); 15 `SELECT Roll, Name FROM Student`
(6.10.4); 16 SQL as the database tool (6.7); 17 query function (6.7); 18 SQL is a collection of statements
(6.7); 19-22 PK, FK, composite (6.4.1); 23-25 relation conditions, same type, PK role (6.4.1, 6.5); 26 1:1
(6.5.1); 27 PK change after relation (6.4.1, with the mistake box); 28 PK and FK not the same (6.4.1); 29 why
composite PK (6.4.1); 30 same PK field in two tables = 1:1 (6.5.1); 31 database of financial institutions
(6.14); 32-36 encryption, confidentiality, data protection methods (6.12, 6.13).

## 6. Answers from outside ICT C6 (for your veto)

ICT C6's own questions ask these, but its text never explains them. Each is answered briefly in my own words
(general textbook knowledge; Mahbubur's older book was only a pointer to what is asked):

1. MS Access data types (Memo, OLE Object, Currency, Lookup Wizard, Hyperlink, Yes/No, AutoNumber, Text 255,
   Date 8 bytes): table 6.5.
2. Sorting and indexing, the difference table: 6.11. Its memory row (sorting makes a whole sorted copy, so it needs more memory than an index) and "an index slows INSERT/UPDATE/DELETE" follow Mahbubur's p349 and the test papers' answers (2026-12-23), because CQ E1 and the 2026 tests ask it.
3. Database administrator: 6.6.
4. DBMS components (5) and disadvantages: 6.6.
5. Data corruption: 6.12.
6. Validation rule = CHECK; Required = NOT NULL; Field Size, Input Mask: 6.4.2.
7. Data vs information table: 6.1.1 (slide).
8. Firewall and DMZ figure (CQ6): 6.12.
9. Candidate/alternate key, one line: 6.4.1.
10. DES, AES, IDEA, RSA, ECC one-line facts (key sizes): 6.13.

From the class slide (only additions): data hierarchy pyramid, kinds of data tree, data vs information,
"datum", uses of databases, DBMS functions list, query types (select, parameter, crosstab, action), QUEL/QBE,
IDEA.

## 6b. Added from the 2026 test papers (Miad, 2026-12-23)

The 2026 college test papers (Sources/Hsc Ict Test Paper 2026) ask, in almost every college, two given tables:
(c) the data types of the fields, (d) which relation is possible. Added: table 6.3 field vs record; 6.3.1 the usual
fields and their types (table 6.6); 6.3.2 a test question answered (table 6.7, given.db); 6.5.2 the four steps to
find the relation, answered on the same tables; table 6.12 DDL vs DML; Command 6.19 (fill a new column with UPDATE);
Command 6.33 (MAX per group).

## 7. Left out, with reasons

| Item | Reason |
| --- | --- |
| Install steps 1-12 and their screenshots (p602-603) | Miad, 2026-12-23: not asked in any Remember box or board question; students skip long text |
| Execute SQL / Browse Data screenshots | replaced by the real result grids, the same data |
| Encryption dialog screenshot (p623) | shows no idea not in the text |
| Lesson plan, individual and group work prompts | classroom tasks, not notes; the group-work answer (Student-Result = 1:M) is in 6.5 |
| MCQs pp. 631-641 | not in the scan |
| Mahbubur-only topics: E-R diagrams, DBMS types (hierarchical, network), Access forms/reports/objects, Access practical steps, 3DES details, Office password steps | older syllabus, not in ICT C6 (your instruction) |
| Runs of the operators (7 and 2, NULL arithmetic, joining text), the run of the textbook's broken CREATE TABLE, the CHECK, NOT NULL and parent-row refusals, IS NULL query, the roll-mismatch query | Miad, 2026-12-23 (test-paper review): not asked in any 2026 test or board CQ; the facts stay in tables 6.13 and 6.9 and the mistake boxes |
| The second spelling "Tution_Fees", "TahminaMrridul", "FatemaRaka" | written correctly once; the mismatches are minor typos |

## 8. Textbook mistakes in the notes (each tested in SQLite)

CREATE DATABASE/USE (6.9.1); Students_Information CREATE: Group, comma, Access types (6.9.2, real error);
CREATE TABLE AS with column list (6.9.3); RENAME (6.9.4); ADD "adds records", ADD (a, b), MODIFY renames /
memo / localaddress (6.9.4); TRUNCATE (6.9.5, real error); DML "indexing and sorting" (6.10); INSERT with
missing columns and double quotes (6.10.1); UPDATE Polash/Anis reversed (6.10.2); Group unquoted in the SELECTs
(6.10.5); Result rolls 3015/6054 (6.10.6, real query); operators: &, +, \, ^, Mod, ++, !, IS (6.7.2, real runs);
PK cannot change after a relation (6.4.1); 128-bit sentence under RSA/ECC (6.13). All 17 of PLAN.md.
