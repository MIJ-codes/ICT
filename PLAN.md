# Plan: ICT student notes (read after CLAUDE.md)

HSC (Class 11–12) Information and Communication Technology, for Miad's students.

## Status

| Chapter | File | Status |
| --- | --- | --- |
| 4 Web Design and HTML | `Chapter4_Web_Design_HTML.tex` | rebuilt (69 pages): vector browser outputs, drawn SVG pictures, HTML syntax boxes |
| 5 C Programming | `Chapter5_C_Programming.tex` | rebuilt (85 pages): real gcc outputs, split program boxes |
| 6 Database | `Chapter6_Database.tex` | written 2026-12-23 (49 pages): 57 real SQLite Command boxes, 11 figures, all 17 textbook mistakes; coverage `Ch6_Coverage.md`; waiting for Miad's review |
| Cover | `style/cover.tex` | on hold: Miad will redo the cover later |

## Chapter 6 plan (Miad approved 2026-12-22)

Sources (in `../Sources/` then, never pushed; filed by chapter on 2026-12-25, new paths in CLAUDE.md "Where the sources are"): `ICT C6.pdf` = the new English-version textbook chapter (SQLite +
DB Browser, 25 lessons, pp. 587-647; MCQ pages 631-641 are not in the scan), the spine and most important;
`HSC_ICT_Book_By_Mahbubur_Rahman.pdf` database chapter = PDF pages 335-389 (Bangla, older MS Access syllabus:
practical pp. 368-384). The textbook's own board questions still ask Access-era things (Memo, OLE, Currency,
Lookup Wizard, AutoNumber, indexing vs sorting, validation rule), so both are needed.

Source rank (Miad, 2026-12-22): ICT C6 is THE book his class follows. Mahbubur is very old: nothing comes
from it on its own authority. It may only give a short answer where ICT C6's own Remember boxes or board
questions ask what the ICT C6 text never explains, and each such item is listed for Miad (coverage file).

Miad's direction: read top to bottom, every idea prepares the next; **emphasise SQL syntax and how a statement
is built clause by clause**, more than whole programs. No reference section (Ch4/Ch5 have none): each Access
item sits where its topic is (data-types table with an Access column; validation rule/required beside the
constraints; indexing and sorting in their own place). Query practice: yes. Sample first, then the chapter.

One running example, `school.db`: the textbook's Student table (9001 Aminul, 6005 Saiful, 10012 Mostafa,
3015 Fatema, 6054 Sayeda) and its Result table; theory, keys, relation figures, SQL all use the same rows.

Third source (2026-12-22): `../Sources/ICT C6 Slide.pdf`, a teacher's 55-slide class presentation (Bangla/English,
scanned). Lecture support only: it may add emphasis or an example, never remove a textbook topic (CLAUDE.md rule).
It adds: data hierarchy (bit > character > field > record > file > database, levels 0-5; pyramid figure); types of
data tree (Numeric: integer, floating point; Boolean: true, false; Non-numeric: character, string, object); data vs
information 6-row table and the marked table example; "data" = plural of Latin datum, data + base; Elmasri &
Navathe definitions of database and DBMS; uses of databases (education, telecom, banking, airlines, statistics,
HR); 10 DBMS functions; query types (Select, Parameter, Crosstab, Unmatched, Action: Append, Update, Delete,
Make-table); query languages QUEL, QBE, SQL; relation conditions (common field, a primary key, same name/type/size);
Teacher/Course/Class_Routine tables for 1:1, 1:M, M:1, M:M (also in the textbook, pp. 596-597); encryption
methods Caesar, DES, IDEA. The slide repeats the textbook's SQL mistakes (RENAME, MODIFY, Access types, double
quotes) and adds its own typos (SELTCT, ORDERED BY): those are not copied anywhere.

Order:
1. Why a database: college story, 5 problems with paper, what a DBMS does (store/retrieve/update/delete);
   data (datum) vs information (table + marked example), types of data tree, data hierarchy pyramid;
   memory and files (short); database definition, uses of databases.
2. The table: one labelled figure (header/body; field = column = attribute; record = row = entity; value;
   entity set). NULL vs 0 vs ''.
3. Data types: SQLite (TEXT, INTEGER, REAL, BLOB, NULL) + Access column (Memo, Currency, OLE, Date 8 bytes,
   Text 255, AutoNumber, Yes/No, Hyperlink, Lookup Wizard).
4. Keys and constraints: key field, primary, composite, foreign, unique/alternate; PK vs FK table;
   NOT NULL, UNIQUE, PRIMARY KEY, FOREIGN KEY, CHECK, DEFAULT (+ Access validation rule, required, input mask,
   field size, default value) - these feed CREATE TABLE later.
5. Relations: conditions, 1:1, 1:M, M:1, M:M with junction table, degree.
6. DBMS and RDBMS: functions, characteristics (ACID), uses, relational vs NoSQL, software list.
7. SQL: history (Codd 1970, SEQUEL, IBM 1974, commercial 1979), working figure, declarative vs general
   languages, DDL/DML/DCL/TCL tree.
8. SQL pieces: operators (arithmetic, comparison, logical, BETWEEN, IN, LIKE % _, IS NULL, concatenation),
   expression, literal.
9. Tools: SQLite + DB Browser: install as ~6 steps, menus as one table, create-table dialog (NN/PK/AI/U)
   as a drawn vector figure.
10. DDL built up: CREATE DATABASE/USE -> CREATE TABLE in steps (column, type, constraint, composite PK, FK)
    -> CREATE TABLE AS SELECT -> ALTER (ADD, MODIFY, DROP, RENAME) -> DROP -> TRUNCATE.
11. DML built up: INSERT (one row, column list, many rows); SELECT one clause at a time: * -> columns ->
    expressions -> WHERE (=, AND/OR/NOT, BETWEEN, IN, LIKE, IS NULL) -> ORDER BY -> SUM/AVG/COUNT/MAX/MIN ->
    GROUP BY -> HAVING -> full clause order; UPDATE, DELETE; JOIN (WHERE a.ID = b.ID, and INNER JOIN ON).
12. Sorting and indexing: ORDER BY vs CREATE INDEX, difference table (asked by ICT C6's own questions).
13. Security: CIA goals, components, importance; GRANT/REVOKE, COMMIT/ROLLBACK/SAVEPOINT syntax.
14. Encryption: plaintext, ciphertext, key, algorithm; Caesar worked (ADNAN JAAMI -> DGQDQ MDDPL, shift 3;
    AZAD -> BABE, shift 1); symmetric vs asymmetric figures + table; AES, DES, RSA, ECC (textbook) + IDEA (slide).
15. Corporate and government databases: features, need, Bangladesh examples, data warehouse/lake.
16. Query practice: the textbook CQ tables (patient, employee, product/inventory, student/result, routine)
    as SQL exercises, each with its real result.
Estimate 35-45 pages.

Boxes (Miad reviewed the first sample 2026-12-22; see CLAUDE.md "SQL"):
- SQL syntax box = the slate syntax box of Ch4/Ch5, general forms only.
- Command box = the amber Program box with the word "Command": one command, or one statement built step by step
  (every step its SQL with the new part marked and its real Result). No build-up box.
- Data tables: DB Browser look, full size, breakable; Before/After for INSERT/UPDATE/DELETE.
- Relation figures: the real tables side by side, rows coloured and linked (no table cards).

Pipeline: `_tools/sql/NAME.sql` + `_tools/sql6.py`: run in real SQLite (Python sqlite3 3.43), write code and the
real result grid to `Figures/ch6/gen/`. Syntax SQLite lacks (CREATE DATABASE, USE, MODIFY, TRUNCATE,
`RENAME a TO b`, GRANT) is shown in the syntax box marked MySQL/Oracle, with the SQLite form run beside it.

Textbook mistakes found (flag with \bookwrong / bookmistakes; confirm each with a real SQLite run first):
1. CREATE DATABASE and USE do not exist in SQLite (a database is a file; DB Browser: New Database).
2. Students_Information CREATE TABLE: comma before `)` (error); column `Group` is a reserved word (quote it);
   `Number`, `Text(20)` are Access types.
3. `RENAME Students_info TO Students` is not SQL: `ALTER TABLE ... RENAME TO ...` (MySQL: RENAME TABLE).
4. `ALTER TABLE ... MODIFY` is not in SQLite; `memo(50)` is an Access type.
5. "ADD command is used for adding new records": ADD adds a field (column).
6. CREATE TABLE new (column list) AS SELECT: refused by SQLite.
7. INSERT fills columns Section and Class_start_date that the table lacks; uses double quotes right after
   saying strings take single quotes.
   (9's & vs ||: confirmed in SQLite, q_concat: 'Fatema' & 'Raka' gives 0.)
8. Result table gives student 3015 roll 1 and 6054 roll 12 (Chemistry); the Student table says 2 and 8
   (confirmed in SQLite, q_rollcheck).
9. Operators: `\` "Unrivaled Share" = integer division; "Mod Reminder" = remainder; IS "used to set Null
   value" = tests for NULL; `++` is not an SQL operator; "in SQL the concatenation operator is &": & is Access,
   standard SQL/SQLite use ||.
10. DML said to do "indexing and sorting": indexing is DDL (CREATE INDEX).
11. "After a relation the primary key cannot be changed": overstated (ON UPDATE CASCADE).
12. A loose sentence about a "128-bit block cipher" sits under RSA/ECC: it describes AES.
13. UPDATE example (p617): "the name should be Polash instead of Anis", then SET name = "Anis" WHERE name =
    "Polash": reversed (and double quotes).
14. TRUNCATE TABLE (p618 Know That): SQLite has no TRUNCATE (syntax error, confirmed); `DELETE FROM t;` without
    WHERE empties the table (SQLite does it the fast way itself).
15. `Group` unquoted in every SELECT of pp.619-621 (GROUP BY Group): syntax error in SQLite (confirmed); write
    "Group" in double quotes or name the column Grp/StudentGroup.
16. ALTER TABLE ... ADD (col1 type, col2 type): SQLite takes one column per ADD, no brackets (confirmed);
    MODIFY "changes the field name": MODIFY (MySQL/Oracle) changes type/size, never the name; the MODIFY and
    DROP examples use localaddress, which was never added (Fathersname was).
17. Operator table additions to 9: `^` power and `!` are not SQLite operators (unrecognized token, confirmed);
    `+` does not join strings ('Fatema' + ' Raka' gives 0, confirmed); `Mod` and `\` are Access: SQLite uses %
    for remainder and / gives an integer result for two integers (7/2 = 3).
Checked and NOT mistakes (no box): `ALTER TABLE t DROP col` works in SQLite 3.35+ (COLUMN optional); a PRIMARY
KEY column NOT NULL is right for standard SQL (SQLite quirk: a non-INTEGER PK accepts NULL: a one-line note
only); double-quoted strings run in SQLite only as a fallback (a column name is meant): mention once with 7.
Other sources: Mahbubur calls the other attributes of a composite key "alternate keys" (wrong: an alternate key
is a candidate key not chosen as PK) and counts four relation types (textbook three); Mahbubur's Caesar
alphabet row shifts back 3 while its example shifts forward 3. The slide's typos (SELTCT, ORDERED BY) and its
"common field names must be the same" (textbook: need not) are not copied. Logs: _tools/ch6_textbook_log.md,
_tools/ch6_mahbubur_log.md (every page, every Remember, every board question).

## Chapter 4 work list (done 2026-12-21; kept for the review)

- Shorten theory to bullets/tables; merge repeated definitions (homepage, subdomain, request–response flow told 4 times).
- Remove triple coverage (attribute table + example + "what to notice" repeating it); merge duplicate examples.
- Fix: frameset "what to notice" (copied from audio/video); Unicode Bangla example has no Bangla;
  mini project wraps semantic tags in `<center>`; IP network/host split needs "Class C /24"; vague inline/external image.
- Real browser screenshots for every example.
- New figures: Internet vs WWW, how a page is fetched (URL→DNS→IP→HTTP), IP split, domain tree,
  static vs dynamic flow, FTP, domain vs hosting, HTML tree, relative-path folder tree, colspan/rowspan grid, block vs inline.
- After the 2026 test papers (2026-12-23): website structures get the textbook's advantages/disadvantages
  (tab:c4-structadv), how to tell a structure from a figure, which to choose and the board facts (structures and
  tables with rowspan/colspan are the most asked). Tables section opens with what a table is and the board weight.
  Left out: the semantic-tags example (43_semantic, the same picture as the div layout; its html stays in html/),
  the frameset bullets that repeated its syntax box. Marquee, image map, media and frames keep one example each
  (no Remember box asks more). Forms and the mini project stay (textbook Remember boxes).

## Chapter 5 work list

Done 2026-12-23 (after the 2026 test papers, Miad: "do everything"): the note had stopped at goto; textbook
pp. 531-562 were missing. Added 5.16 Series in four statements (the textbook's series structures, converting one
loop into another, sum 1..n / 1+3+5 / factorial in for, while, do-while, if-goto; squares, n(n+1), a series from
input; Fibonacci, prime, GCD and LCM of three), 5.17 Arrays (1D, 2D, 3D; figures 11, 12), 5.18 Functions (library and
user-defined, parts, recursion); token. Left out as repeats of a program kept: oct_dec_hex, hex_dec_oct (dec_oct_hex
kept, %o/%x input noted), upper_lower (lower_upper kept, +32 noted), inch_cm (feet_m kept), pattern_row (one line
noted under pattern_num); their sources stay in _tools/c. Not made into programs (repeats): textbook Examples 3, 5, 6
(2+4+..+n, 1+3+..+100, 2+4+..+100: one line under Program "1+3+5"), GCD of two in three loops (gcd kept), the 3D array
program (theory kept), class works p547, individual works (two functions; Fibonacci with an array).


- Shorten theory (pp. 88–132 of the old book) to bullets/tables.
- All 124 programs: compile and run, real outputs; trace algorithms and flowcharts; fix the ~13 broken algorithms.
- Share algorithm+flowchart where for/while are identical; remove the one exact duplicate (Sum 1..n with for, twice).
- Comment rule (CLAUDE.md); readable full-width flowcharts.
- Small fixes: duplicate "Algorithm Examples" heading, 3D-array output, feet→metres constant, pseudocode examples.
- New figures: memory hierarchy, variable as a box, array indexes, 2D grid, loop trace, prefix/postfix, function call.

## Later (after notes)

- Cover pages (Miad), other work Miad mentioned.
