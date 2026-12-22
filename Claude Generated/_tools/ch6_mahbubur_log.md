# Mahbubur Rahman, database chapter (Bangla, Access era), read page by page

Source: ../Sources/HSC_ICT_Book_By_Mahbubur_Rahman.pdf, PDF index i = printed page i+1 (i335 = p336).
Only what the textbook lacks or says differently is noted in detail.

## p336 (i335) contents
- Outcomes: concept and functions of DB management; RDBMS concept, characteristics, description; practical: create
  database; data security concept and importance; need for and methods of encryption. Content: concept, DBMS
  (functions, RDBMS, characteristics, uses), creating database (query, sorting, indexing, relation, corporate,
  government), data security, encryption. 35 periods.

## p337-338 (i336-i337) 1 Concept of database management
- Data: plural of Latin datum (an item of information); smallest parts of information; processed into
  information; e.g. employee name, designation, code, salary; symbols, pictures. Figure: scattered words
  (data) vs the arranged table Code/Name/Designation/Salary 001 Rayhan Officer 7800, 002 Ishak Operator 5000
  (information).
- Database: data = facts, base = store; related data tables/files; can hold tables, queries, forms, reports,
  macros, modules. Scattered facts are not a database: related (voter list, employee files).
- Advantages of using a database: 1 very fast presentation; 2 efficient handling; 3 stored data can be updated;
  4 sort ascending/descending; 5 rearrange data in short time.
- Elements of a database: data, record, field, data table. Access employee table figure (ID, Name, JobTitle,
  Department, Address, JoinDate, Salary; 11 rows Aminul..Sahadat) labelled field, record, data.
  Data = anything put in a field (Jabbar under Name, Dhaka under Address, Officer under Job Title).
  Record = several fields together, a row. Field = smallest part of a record, a column heading; a cell's data.
  Data table = similar data kept in one table (office branches: admin, accounts, sales: three tables, one file).
- Data entity and attribute: entity = something that identifies an object; table name (Employee data) ...
  Employee data table (Name, Joining date, Designation, Age, Address: Javed Ahmed 5/3/09 Operator 31 Paribag;
  Atikur Rahman 2/8/08 Worker 28 Khilgaon; Abul Hossen 3/4/08 Assistant 27 Goran; Siraj Ahmed 1/2/09 Assistant 26
  Rampura). Figure: entity "Employee info" -> attributes Name, Joining date, Designation, Age, Address.
- Entity set: similar entities; a database can be called an entity set. Attribute: field describing an entity;
  values of the 5 fields of one employee = an entity set or record (Javed Ahmed, 5/3/02, Operator, 31, Paribag).
- Value: value of an attribute (Name = Javed Ahmed, joining date = 05/03/09); attribute:value table.

## p340 (i339) E-R Model; Key
- E-R model: method to show relations between entities of entity sets; widely used in design. 1970 E.F. Codd:
  primary key to relate two databases; split a big database into tables, relate by a common field.
  Company example: employee file (code, name, address), department file (code, department, designation), salary
  file (basic, house rent, medical, bonus, code): employee code common = primary key.
  Student entity (student ID, admission date, age, address) and Course entity (course name, fee, student ID, year):
  E-R diagram: rectangles = entity sets, ellipses = attributes (key attribute shaded), diamond = relation on
  common attribute student ID.
- Key: field by which other fields are identified; roll number finds other info. Types: primary, composite
  primary, foreign.

## p341 (i340) Primary, composite, foreign key
- Primary key: values separate a record from all others; unique, no duplicate. Table Student ID/Roll No/Name/Class:
  5001 010 Rakib Ten; 5002 015 Zawad Nine. Student ID = PK.
- Composite primary key: when no single PK, two or more attributes together; "one of these is taken as primary key
  and the others are called alternate keys" [Mahbubur mixes composite with candidate/alternate keys: an alternate
  key is a candidate key not chosen as PK. Notes: define candidate/alternate correctly]. Roll No + Class (same roll
  in different classes).
- Foreign key: PK of one table used as an ordinary field in another. Customer table (Cust ID PK, Name, Phone No,
  Address: 1001 Sajjad Hossain 8978781 Uttara Dhaka; 1002 Jafar Ahmed 7312309 Mirpur Dhaka; 1003 Rafiqul Islam
  7344431 Motijheel Dhaka; 1004 Sakibur Rahman 807676 Kallanpur Dhaka); Order table (Order No, CustID FK, Order
  Date: 212204 1001 09/12/2011; 212209 1002 12/04/2012; 212208 1003 23/01/2012; 212201 1004 01/01/2012).

## p342-344 (i341-i343) PK vs FK table; database software; 2 DBMS; functions; RDBMS; characteristics; uses;
## 3 Creating a database (Access)
- PK vs FK table (6 rows): 1 PK identifies an entity fully / FK = PK of one table used as an ordinary key in
  another; 2 every value unique / always references a PK; 3 not NULL / can be NULL; 4 parent / child; 5 identifies
  data / creates relation between two tables; 6 one PK per table / a table can have several FKs from different
  tables.
- Database software: stores data and arranges/uses it.
- DBMS: set of programs to access, store, control, manage related data; main three tasks: 1 database creation,
  2 database interrogation, 3 database maintenance. DBMS = coordinator between database and users (figure:
  Application1..N -> DBMS -> Online data, Database, Data Dictionary). Oracle, MySQL, Access.
- DBMS types: client-server, distributed, web-enabled database.
- 2.1 Primary functions (11): create DB, enter and store data; find and correct errors; delete unneeded data;
  search and query; make and print reports; sort by a field; reduce duplication; print all or part; update; data
  security and user control; backup and recovery.
- 2.2 RDBMS: relation between tables through PK and FK; Access, Oracle, MySQL.
- 2.3 RDBMS characteristics (13, Access era): easy tables and entry; relations between tables and data exchange;
  find needed data among many; control entry with validation; fine maths on numbers; labels/reports in many
  formats; labels; entry forms; many users at once; exe files; attractive forms and charts; data from other
  programs; application programs.
- 2.4 RDBMS applications: bank/insurance accounts; hospital patients; railway ticketing and scheduling; airlines;
  education student info and results; employee records; e-commerce and e-payment; census and voter list;
  government ministries; all work of big organisations.
- 3 Creating a database: objects table, query, form, report, macro, module; Access three ways: Database Wizard,
  menu, database language. Database window (Access 2000): Tables tab, Queries tab ...

## p345-347 (i344-i346) Access objects; creating a data table; data types; field properties; inserting data
- Objects: Tables; Queries; Forms/Reports (report = data shown/printed in chosen format); Page (data access page for
  Internet/intranet); Macro (small program); Module (procedures, Visual Basic editor).
- Creating a data table: table = basic element, rows and columns; unique table name; each column a name and data
  type. Access "empolyee" table (ID, name, job title, department, address, join date, salary) 11 rows. Relations
  through unique key fields.
- Data types (Access): Text/Character (letters and numbers, max 255 characters); Number/Numeric (numbers only, no
  letters); AutoNumber (serial: Sl.No, ID No, Roll No; entered automatically); Currency (money: tuition fee, salary,
  exam fee, service charge); Date/Time (date of birth, joining date, admission date); Logical (Yes/No, True/False,
  On/Off: present/absent, married/unmarried); Memo (letters, numbers, symbols, dates up to 65,536 characters:
  remarks); OLE Object (Object Linking and Embedding: data from other software linked/embedded: pictures, sound);
  Hyperlink (link to web pages/files); Lookup Wizard (choose input from a list).
- Field properties (Text): Field Size (characters); Format (@ any character required, & character or space
  optional? book: @ only character input, & any number or character, < lowercase, > uppercase); Input Mask (Text,
  Number, Date/Time, Currency: controls how data is typed); Caption (heading in datasheet, up to 255 chars); Default
  Value (all types but AutoNumber and OLE: value filled in automatically); Validation Rule and Validation Text
  (rule checks input; text shown when it fails); Required (must enter, cannot leave blank); Allow Zero Length
  ("" string); Index (for indexing). Figure: Table1 design view properties.
- Individual work: field structure for a college database.
- Inserting data (Access): open DB; Tables tab double-click table; type in first field of the empty row; close: saved
  automatically.

## p348-350 (i347-i349) Save entry; 3.1 Query; SQL; 3.2 Sorting; 3.3 Indexing; difference; 3.4 Relation
- Save an entry: saved automatically when input/edit finishes; Record > Save Record or save button.
- 3.1 Query: find needed data/records quickly from a large database by a logical expression; records meeting the
  condition are the result: City = "Dhaka". Uses operators. Query does entry, delete, modify, display. The language
  for queries = query language.
- SQL query: popular query language; SQL = Structured Query Language; data manipulation and definition; once only
  on mainframes, now desktops. Mainly three parts: SELECT, FROM, WHERE: SELECT a1, a2, a3, ... FROM r1, r2, r3, ...
  WHERE p;
- SQL features: close to English; non-procedural; used by many kinds of users; many tasks: query data; insert,
  update, delete; create, modify, delete objects; control access; ensure consistency.
- Query expression: City = "Dhaka"; built from literals, constants, operators.
- 3.2 Sorting: arranging data ascending or descending = SORT; a new sorted file is made; sort output takes more
  memory than index output and is slower, so little used; Memo, Hyperlink, OLE fields cannot be sorted. Figure:
  Name/Designation/Salary before and after sorting by Salary descending (Hasan Tareq Accountant 13500; Abdur Rashid
  Office Assis. 6700; Sakibur Rahman Manager 35000; Mojibur Rahman Pieon 3850; Raihan Miah Driver 7500 ->
  35000, 13500, 7500, 6700, 3850).
- 3.3 Indexing: arranging record addresses in a logical order without changing the main file; index file holds
  addresses; alphabetically or numerically on one or more fields; index expression.
  Conditions: usually on key field; give the index a matching name; index expression for the values; a table can
  have one or more index files but only one is active.
  Advantages: data found easily; index updates automatically when a record is entered; faster work; sorting,
  searching, reporting, querying faster; main file unchanged.
  Disadvantages: more memory with several fields; update/delete slower with many indexes; data entry slower.
  Figure: Roll/Name/Age before index (1 Jahangir Alam 22; 3 Shirin Sultana 21; 7 Abbas Ali 19; 4 Zakir Hossain 24;
  9 Firoz Rashid 17; 5 Babul Khan 23) and after (by Roll: 1, 3, 4, 5, 7, 9). New records -> index updated
  automatically; active index controls List.
- Indexing vs sorting table (5 rows): keeps main table unchanged / rearranges records by a field ascending or
  descending; record numbers of the main file not changed / changed; arranges scattered records faster / takes
  more time; a new index file is made and main file unchanged / the sorted main file is stored in memory (new
  file); index updates automatically on insert or edit / sorted file is not updated: sort again.
- 3.4 Relation: relation between two or more tables on a common field; relational database; E.F. Codd 1970.
  Conditions: 1 at least one common field, same name, type, size [textbook: name need not match: follow textbook,
  note]; 2 one field must be a primary key, data unique; 3 tables/files must be open at the same time [Access era].

## p351-353 (i350-i352) Relation types; parent/child; 1:1; 1:M; M:1; M:M; creating relationships (Access)
- Types: 1:1; 1:M or M:1; M:M. Figure: Customer.dbf, Purchase.dbf and an index file Purchase.cdx (CustId ->
  Record #: index lookup / record pointer).
- Parent and child databases: the controlling database worked on directly = parent; related one = child.
- 1:1: one record to only one record; a basic database split into tables; Emp_ID common: employee (Emp_ID, Name,
  Designation, Address: 101 Tareq Accountant Mirpur Dhaka; 102 Hasan Pieon Raipura Narsingdi; 103 Jabbar Driver
  Uttara Dhaka; 104 Rashid Office Assit. Asulia Savar) and salary (Emp_ID, Basic, Medical, Conveyence: 101 7500 1500
  2000; 102 3500 1000 1000; 103 4200 750 800; 104 5500 850 1200).
- 1:M: one supplier supplies many items: Supplier.dbf (Sup_Id, Name: 001 Shaheen .. 009 Fakrul) and Orders.dbf
  (Sup_Id, Items: 001 Chair, Table, Printer, Computer, Modem; 002 Water bed, Rug; 003 Chair; 004 Sofa). Opposite =
  M:1.
- M:1: many parent records to one child record; Phone.dbf (Location, Phones: Home 031-829530 ...) to Contact.dbf
  (Sakib Hasan, Abdul Jabbar, Shirin Sultana): officer has many phone numbers.
- M:M: needs a third (junction) table: Order (Order_ID, Cust_Name: 1001 Md.Jahid; 1002 Abul Hasan; 1003 Yunus Khan;
  1004 Tareq Zaman), Product (3001 Computer, 3002 Printer, 3003 Scanner, 3004 Keyboard), Order Details (Order_ID,
  Product_ID, ProductName, Cust_Name: 1001 3001/3003/3004; 1002 3001-3004; 1003 3002-3004). [Junction repeats
  names: not normalised; notes keep only the two keys.]
- Creating relationships between tables (Access): Employee1 (Employee number, salary) and Employee2 (number, name,
  job title, address: 1 Ahmed Officer Dhaka; 2 Sattar Driver Khulna; 3 Tareq Officer Jessore; 4 Mahmood Manager
  Barisal; 5 Jabbar Operator Sylhet; 6 Kamrul Pieon Comilla); Tools > Relationships; Show Table; Add both; Close ...

## p354-356 (i353-i355) Access relationships cont.; reports; applications of database
- Drag Employee number onto Employee number; Edit Relationships dialog: Enforce Referential Integrity, Cascade
  Update Related Fields, Cascade Delete Related Records, Relationship Type One-To-One; Create; 1-1 line; save.
  [referential integrity / cascade = useful idea for FK and mistake 11 (ON UPDATE CASCADE).]
- Report: requested information arranged; from tables/queries; calculated fields. Uses: show needed information;
  accounts results; charts; mailing labels; income-expense of years.
- Formatted report parts: report header, page header, group header, detail, page footer, report footer (meanings).
  Auto report steps (Columnar/Tabular). [Access-only, no SQLite/textbook equivalent and no board question:
  LEAVE OUT, list in the left-out table.]
- Applications of database: government institutions (education ministry, statistics bureau, election commission,
  education board, tourism, export promotion, agriculture, banks); business (inventory, order processing, payroll,
  accounting, shipping); billing (electricity, water, gas, phone, prepaid); banking (accounts, balance, loans,
  credit cards); airlines (reservation, scheduling); education (student information, registration, results) ...
  (cont.) finance (holdings, buying/selling, stocks, shares, bonds, analysis); production (output, stock, demand,
  orders, store); human resources (personal files, salary, overtime, income tax, bonus).

## p357-359 (i356-i358) 3.5 Corporate database; 3.6 Government; 3.7 Data security; 3.8 Encryption
- 3.5 Corporate database: big businesses (bank, insurance, mobile companies, financial institutions) link head and
  branch offices over a network/Internet; database of departments' data; centralised or distributed. Kinds listed:
  simple sequential files; indexed sequential & random access files; hierarchical DBMS (IMS); network DBMS (IDMS);
  relational DBMS (ORACLE); end-user DBMS (DBASE, PARADOX, ACCESS); spreadsheets (EXCEL, QUATTRO PRO). Must be
  controlled and secured. Popular: Oracle, SQL Server, Sybase, MySQL, FileMaker, Access.
- 3.6 Government database: ministries; census collected house to house, stored, ministries use it for development
  decisions. Uses (long list): voter ID with photos; holding numbers, land tax, income tax; public exam results;
  literacy and pass rates; land surveys; criminals' photos and fingerprints; research; statistics bureau, election
  commission, BANBEIS; census, agriculture census, economic data; marriage, divorce registration; birth and death
  rates; accidents; law, courts, cases, ordinances; government files and surveys; urban/rural records;
  district/thana records; military; income/expense, revenue, budget; GDP, per-capita income, foreign loans; stock
  market; income tax, customs, import-export, remittance.
- 3.7 Data security: controlling access to the database; protects computer, database, websites from destructive
  forces and unauthorised users; also called information security (IS) or computer security. Controls: 1 no
  access without permission; 2 protect users' rights to data; 3 control disk use; 4 control system resources;
  5 audit and control user actions. Needs: confidentiality (read only by authorised), integrity (changed only by
  authorised), availability (easily available to authorised).
- 3.8 Encryption: plain text -> cipher text unreadable to others; authorised person has the key; protects
  privacy against unwanted access; data sequence = encryption key; decipher/decrypt before use. Example AZAD ->
  BABE ("next letter": A->B, Z->A, D->E) (checked: correct).
- Applications of encryption: protect secret data; banks sending client and financial data; embassies' messages;
  military secret communication; e-mail programs; websites holding address, credit card numbers.
- Two schemes: symmetric (secret-key) and asymmetric (public-key) ...

## p360-362 (i359-i361) Symmetric/asymmetric; methods; summary; exercise MCQ 1-10
- Symmetric (secret-key, "conventional encryption"): same key both ways; both agree a secret key beforehand;
  strong algorithm; keep the key secret. Figure: plaintext -> encryption algorithm (e.g. DES) -> transmitted
  ciphertext -> decryption algorithm -> plaintext, secret key shared. Components: plain text; encryption algorithm
  (DES, Triple DES, AES); secret key; cipher text; decryption algorithm.
- Asymmetric (public-key): encryption key public; only receiver has decryption (private) key; two different keys;
  newer. Figures (a) encryption with Alice's public key / private key (RSA); (b) authentication: encrypt with Bob's
  private key, decrypt with his public key (digital signature idea). Components: plain text, algorithm, public and
  private keys, cipher text, decryption algorithm.
- Methods of encryption: Caesar code (since Julius Caesar, still used in computers); DES (US National Institute of
  Standards and Technology, formerly National Bureau of Standards; once popular); Triple DES; AES; IDEA
  (International Data Encryption Algorithm). DES now weak, Triple DES, AES, IDEA used more.
- Summary definitions: data, database, key, primary key, database software, RDBMS, query, indexing ("arranging
  field values and record references in an order for searching"), relation, corporate database ("institutional
  database used by an organisation commercially").
- MCQ 1-10 (answers k k g k g g g gh gh k): database = store of data; numeric field = numbers; name = Text; finding
  data from huge info = database software; collection of data files = database; field name size = Field Size;
  heading = field; fields in one row = record; Auto Number = Serial No; database program = Oracle.

## p363-365 (i362-i364) MCQ 11-66 (facts the notes must allow)
- DBMS example MS Access; Oracle = DBMS software; MySQL = database program; interface for data entry = Forms;
  syntax is not an element of database (record, macro, module are objects); Memo for descriptive writing; PK data
  unique; relational model founder E.F. Codd; PK among roll/name/department/address = roll; FK when Roll common;
  one PK per table; finding data by condition = query; FK links two tables; Name not PK because many share a name;
  database holds application programs; RDBMS concept 1970; Oracle RDBMS; PK field = roll number; minimum files in
  a relational database = 2; not an RDBMS job: blocking many users at once; combine tables = relation.
- Most used non-commercial RDBMS = MySQL; relational data stored as TABLE; related files = related database; sort
  little used because it takes more memory than indexing output; C++ not an RDBMS; query = find something;
  relation types = 4 (1:1, 1:M, M:1, M:M) [Mahbubur counts 4, textbook 3 (1:M and M:1 together): note both];
  one element related to many = One-to-Many; sorting = arranging data; report = presentation as a report;
  query language SQL; data management method = data sheet?; privacy = data encryption; public-key uses 2 kinds of
  keys; who decrypts = lawful user; decrypting needs a password (key); encrypted -> original = deciphering
  (decryption); corporate data stored in one server computer [centralised]; encrypt/decrypt study = cryptography;
  two tables Roll common one row each = One to One.
- Figure a1..a4 -> b3 = Many to One; database programs keep yearly accounts, show info fast, find records; database
  holds tables, queries, forms, reports, macros, modules; field properties Field Size, Format, Caption; sorting =
  ascending, descending, by word/number length?; modern DB software = RDBMS; DBMS examples; Memo and OLE cannot be
  sorted; index on one, two or more fields; to encrypt know plain text, cipher text, key; methods Caesar, DES, IDEA;
  RDBMS in business, education, research; separate all names from a file = make a query.

## p366-367 (i365-i366) MCQ 67-76; creative questions 1-7
- MCQ: from related tables can make separate/extended/relation tables; AutoNumber = serial data entered
  automatically; NID-based table relation through NID field; integer fields: NID? Amount?; records = 200 (200
  students); roll field Text or Numeric; PK candidates roll, registration; find GPA 5 students: indexing, sort,
  query; Zahir uses MS-Access; benefits: reports, record search.
- CQs: 1 student database (name, serial, section, marks): record; conditions for relation; how scattered data are
  arranged (sort/index); benefits. 2 college database: RDBMS; why encryption; make a database; benefits.
  3 Shatadal college fields name, father, address, DOB, roll, section: database; why field types matter; process to
  make it; benefits. 4 Mr Ilias, employee personal and financial files related: database file; why PK needed;
  make relation; evaluate. 5 wizard, indexing: query; why index updates automatically; method for new users;
  teacher's way. 6 birth registration fields: formatted report; need of PK in relation; sample database of 5
  children; benefits. 7 secret file encrypted in MS Word: indexing; why SQL is very high level; how privacy kept;
  logic.

## p368- (i367-) Practical: Access database creation (start)
- Start > Programs > Microsoft Access; File > New; Blank Database; File New Database: name (employee); Create;
  database window; Create table in Design view; Table Design View: Field Name, Data Type, Description; field
  properties below.

## p369-383 (i368-i382) Practical (Access GUI, read as contact sheets)
- Design view fields: Field Name (column heading), Data Type (10 Access types), Description; field properties
  (General tab). employee table 16 rows (Id, Name, Job Title, Department, Address, JoinDate, Salary): 1 Aminul
  Accountant Admin Norshingdi 9/9/90 9200; 2 Morshed Manager Admin Dhaka 11/12/99 9500; 3 Sahid Officer Finance
  Khulna 2/10/97 7000; 4 Ratan Officer Finance Barisal 12/12/96 6000; 5 Safiq Officer Admin Jessore 9/10/93 5400;
  6 Hasan Sales Rep Marketing Sylhet 11/12/94 5500; 7 Tareq Sales Rep Marketing Dhaka 11/9/94 4890; 8 Zahid Sales Rep
  Marketing Chittagong 11/21/94 5400; 9 Rafiq Driver Admin Khulna 11/19/93 4000; 10 Jabbar Peon Admin Dhaka 9/9/93
  2300; 11 Sahadat Director Admin Barisal 10/15/92 11400; 12 Farhana Operator Admin Dhaka 12/11/93 4300; 13 Farid
  Peon Finance Rajshahi 11/17/93 2400; 14 Sahana Receiptionist Admin Tangail 11/21/93 3500; 15 Kasem Officer
  Marketing Khulna 2/10/91 5200; 16 Yusuf Officer Finance Dhaka 12/11/92 4700. [Good practice table for SELECT,
  WHERE, ORDER BY, GROUP BY in the query practice section.]
- Structure: ID AutoNumber; Name Text 15; JobTitle Text 10; Department Text 12; Address Text 18; JoinDate
  Date/Time Short Date; Salary Currency General Number; Notes Memo. "There is no primary key defined" dialog:
  Access offers an ID AutoNumber PK. Save table; data entry in Datasheet view; delete record (Del, warning: cannot
  undo); change structure (Design, Field Size); query file (Design View: Field, Table, Sort, Show, Criteria
  >5000, Sort Ascending; Run "!") [= SELECT ID, Name, Salary FROM employee WHERE Salary > 5000 ORDER BY ID:
  good QBE-vs-SQL comparison, query-by-example]; reports (auto, wizard, design: header/footer); forms (AutoForm
  Columnar, Form Wizard); relationships (conditions 4: common field; common field PK; same name, type, size;
  PK data unique; types 4; Employee1/2 One-To-One).
  [Access GUI steps: LEAVE OUT (DB Browser replaces Access in the new textbook); keep QBE idea, AutoNumber, PK
  warning idea, data types and properties.]

## p383-386 (i382-i385) Need for encryption; methods in detail
- Need: data travels; hackers change data; keep privacy; banks, e-mail, military, embassies (repeat of 3.8).
- Caesar code: simplest, best known; also Caesar cipher, shift cipher, Caesar's code; each plaintext letter
  replaced by the letter a fixed number of places along. Example Plain ABC..Z / Cipher XYZABC..W (shift back 3)
  but "This is a secret message" -> "wklv lv d vhfuhw phvvdjh" (shift forward 3). [Mahbubur's alphabet row and
  example disagree: the example is +3 (checked), the row is -3: notes use +3 consistently with the textbook.]
- DES: widely used, private (secret) key; 56-bit key, 64-bit block, 16 rounds; designed by IBM in the 1970s
  (book says 1970), published 1977, approved January 1979 (US Dept of Defense role); 1999 distributed.net and EFF
  broke a DES key in less than a day: stronger needed.
- Triple DES: DES three times on each block; key bundle K1, K2, K3 of 56 bits each (excluding parity bits); 64-bit
  block; EDE: ciphertext = E_K3(D_K2(E_K1(plaintext))); plaintext = D_K1(E_K2(D_K3(ciphertext))).
- AES: US NIST specification; Belgian cryptographers Joan Daemen and Vincent Rijmen, Rijndael cipher; worldwide;
  key 128, 192 or 256 bits; block 128 bits; 10, 12 or 14 rounds by key size.
- IDEA: designed at ETH Zurich (Switzerland); 128-bit key, 64-bit block; considered very secure; patented in the
  US and most of Europe; free for non-commercial use, licence for commercial.
- File encryption example: shared folders, e-mail attachments, shared workstations; MS Office 2007 128-bit AES;
  third-party tools (Cryptainer, DiskCryptor, cryptoMill, CrossCrypt); Office 2007 Prepare > Encrypt Document,
  password (mixed case, digits, symbols, 8+: M_rahman&96); protect formatting/editing (password to modify,
  read-only). [Office GUI steps: LEAVE OUT; keep "a file can be encrypted with a password; Office uses AES".]

## p387-390 (i386-i389) Sample answers of chapters 1-4 (biometrics, network topology, logic gates, hyperlink):
   not database: nothing for Chapter 6.
