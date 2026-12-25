# Figures of Chapter 6 (Database). Run: python _tools/ch6_figs.py [name ...]
# One function per figure; each saves Figures/ch6/NN_name.svg/.pdf/.png. Look at the PNG after a change.
# The tables and results of SQL examples are not here: _tools/sql6.py makes them from real SQLite runs.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from figlib import *
from icons import *
from icons import _g, _e, _r, _c, _p, _t

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
SL, SLd, SLl = '#49617D', '#273E59', '#E6ECF2'      # slate (the syntax family): table cards
PKc, FKc = '#B7790C', '#3F6FA8'                      # key colours, the same as the PK / FK tags of the grids

# ---- small icons -------------------------------------------------------------------------------
def key(x, y, s, c):
    """A key lying flat, centred at (x, y)."""
    _g(x, y, s)
    _c(26, 50, 17, c); _c(26, 50, 7, 'white')
    _r(40, 45, 50, 10, c, 3); _r(70, 55, 8, 14, c, 2); _r(82, 55, 8, 10, c, 2)
    _e()
def chain(x, y, s, c):
    """Two links: a foreign key points to another table."""
    _g(x, y, s)
    _p('M30 38 H52 A12 12 0 0 1 52 62 H30 A12 12 0 0 1 30 38 Z', 'none', c, 9)
    _p('M48 38 H70 A12 12 0 0 1 70 62 H48 A12 12 0 0 1 48 38 Z', 'none', c, 9)
    _e()
def tableicon(x, y, s, c):
    _g(x, y, s)
    _r(10, 18, 80, 64, 'white', 6); _r(10, 18, 80, 18, c, 6); _r(10, 30, 80, 6, c)
    for k in (52, 67): _r(10, k, 80, 2.5, c)
    for k in (37, 63): _r(k, 36, 2.5, 46, c)
    _p('M16 18 H84 A6 6 0 0 1 90 24 V76 A6 6 0 0 1 84 82 H16 A6 6 0 0 1 10 76 V24 A6 6 0 0 1 16 18 Z', 'none', c, 3)
    _e()

def tcard(x, y, w, name, fields, note):
    """A table card: dark header with the table's name, one line per field (key icons), a note under it.
    fields: (name, type, 'pk' / 'fk' / 'pkfk' / ''). Returns the y of each field line's middle."""
    rh, hh = 40, 50
    h = hh + rh * len(fields) + 10
    shadow(x, y, w, h, 12, 6)
    rect(x, y, w, h, 'white', SL, 12, 2.4)
    o.append(f'<path d="M{x} {y + hh} V{y + 12} A12 12 0 0 1 {x + 12} {y} H{x + w - 12} A12 12 0 0 1 {x + w} {y + 12} V{y + hh} Z" fill="{SLd}"/>')
    tableicon(x + 30, y + hh / 2, .34, SLd)
    T(x + 56, y + hh / 2 + 8, esc(name), 23, 'white', 'start')
    mids = []
    for i, (f, t, k) in enumerate(fields):
        cy = y + hh + 5 + rh * i + rh / 2
        if i % 2: _r(x + 2, cy - rh / 2, w - 4, rh, '#F6F8FA')
        if 'pk' in k: key(x + 26, cy, .36, PKc)
        if 'fk' in k: chain(x + (60 if 'pk' in k else 26), cy, .36, FKc)
        T(x + 84, cy + 7, esc(f), 19, IN, 'start')
        T(x + w - 18, cy + 6, esc(t), 15, '#7b8794', 'end', 'normal')
        mids.append(cy)
    T(x + w / 2, y + h + 30, esc(note), 16, '#5a6773', 'middle', 'normal')
    return mids

def f01_student_result():
    W, H = 900, 330
    a = tcard(40, 30, 300, 'Student', [('ID', 'INTEGER', 'pk'), ('Name', 'TEXT', ''), ('Roll', 'INTEGER', ''),
                                       ('Class', 'INTEGER', ''), ('DOB', 'TEXT', '')], 'one row for each student')
    b = tcard(560, 30, 300, 'Result', [('ID', 'INTEGER', 'pkfk'), ('Roll', 'INTEGER', 'pk'),
                                      ('Subject', 'TEXT', 'pk'), ('Marks', 'REAL', '')], 'one row for each mark')
    y1, y2 = a[0], b[0]
    x1, x2 = 340, 560
    mx = (x1 + x2) / 2
    P([(x1, y1), (mx - 20, y1), (mx + 20, y2), (x2, y2)], SL, 3.2)
    # "one" end: a bar across the line; "many" end: the crow's foot
    P([(x1 + 16, y1 - 13), (x1 + 16, y1 + 13)], SL, 3.2)
    P([(x2 - 22, y2), (x2, y2 - 14)], SL, 3.2); P([(x2 - 22, y2), (x2, y2 + 14)], SL, 3.2)
    badge(x1 + 40, y1 - 24, '1', SLd, 16)
    badge(x2 - 40, y2 - 24, 'many', SLd, 15)
    T(mx, y1 + 60, '1 : M relation', 19, SLd)
    T(mx, y1 + 86, 'one student has', 16, '#5a6773', 'middle', 'normal')
    T(mx, y1 + 108, 'many results', 16, '#5a6773', 'middle', 'normal')
    # legend
    key(mx - 120, H - 26, .34, PKc); T(mx - 98, H - 20, 'primary key', 15, IN, 'start', 'normal')
    chain(mx + 30, H - 26, .34, FKc); T(mx + 52, H - 20, 'foreign key', 15, IN, 'start', 'normal')
    save('ch6/01_student_result', W, H)

def Tn(x, y, s, z=17, c=IN, a='middle'): T(x, y, esc(s), z, c, a, 'normal')
def Tb(x, y, s, z=19, c=IN, a='middle'): T(x, y, esc(s), z, c, a, 'bold')
def TT(x, y, s, z=17, c=IN, a='middle', b='bold'):
    o.append(f'<text x="{x}" y="{y}" font-family="Consolas, DejaVu Sans Mono, monospace" font-size="{z}" '
             f'font-weight="{b}" fill="{c}" text-anchor="{a}" xml:space="preserve">{esc(s)}</text>')
AM, AMl = '#B7790C', '#FFF4DC'     # amber (program family)

def f02_hierarchy():
    """Data hierarchy (slide): bit -> character -> field -> record -> file -> database, as a pyramid."""
    W, H = 900, 450
    lv = [('Database', 'school.db: all the tables', PU, LP),
          ('File (table)', 'Student: all the records', BL, LB_),
          ('Record (row)', '9001, Md. Aminul Islam, 1, 9, ...', GR, LGn),
          ('Field (column)', 'Name = Md. Aminul Islam', OR, LO),
          ('Character', 'A   or   9   or   @', RD, LR),
          ('Bit', '0 or 1  (A = 01000001)', IN, '#eef1f4')]
    cx, top, h, gap = 230, 30, 62, 6
    for i, (n, ex, c, f) in enumerate(lv):
        y = top + i * (h + gap)
        w1 = 110 + i * 56; w2 = 110 + (i + 1) * 56
        o.append(f'<path d="M{cx - w1/2} {y} H{cx + w1/2} L{cx + w2/2} {y + h} H{cx - w2/2} Z" fill="{f}" stroke="{c}" stroke-width="2.4"/>')
        Tb(cx, y + h / 2 + 7, n, 19, c)
        T(480, y + h / 2 + 6, f'Level {5 - i}', 15, '#7b8794', 'start', 'normal')
        Tn(560, y + h / 2 + 6, ex, 17, IN, 'start')
        dash([(cx + w2 / 2 - 20, y + h / 2), (470, y + h / 2)], '#c5ced6', 1.6)
    AR(870, top + 6 * (h + gap) - 20, 870, top + 10, '#7b8794', 4, 14)
    T(858, H - 22, 'bigger', 14, '#7b8794', 'end', 'normal')
    save('ch6/02_hierarchy', W, H)

def f03_datatypes():
    """Types of data (slide): numeric, Boolean (logical), non-numeric."""
    W, H = 900, 300
    B(350, 20, 200, 54, '#eef1f4', IN, 'Data', z=21)
    kids = [(150, 'Numeric', BL, LB_, [('Integer', '45, -7'), ('Floating point', '78.5')]),
            (450, 'Boolean', GR, LGn, [('True', ''), ('False', '')]),
            (750, 'Non-numeric', OR, LO, [('Character', "'A'"), ('String', "'Fatema'"), ('Object', 'photo')])]
    for x, n, c, f, leaves in kids:
        P([(450, 74), (450, 100), (x, 100), (x, 120)], '#7b8794', 2.6)
        B(x - 95, 120, 190, 50, f, c, n, z=19, c=c)
        k = len(leaves); lw = 92 if k == 3 else 120
        for j, (l, e) in enumerate(leaves):
            lx = x + (j - (k - 1) / 2) * (lw + 8)
            P([(x, 170), (x, 190), (lx, 190), (lx, 208)], '#7b8794', 2.2)
            rect(lx - lw / 2, 208, lw, 44 if not e else 64, 'white', c, 8, 2)
            T(lx, 236, esc(l), 15 if k == 3 else 16, IN)
            if e: Tn(lx, 258, e, 14, '#5a6773')
    save('ch6/03_datatypes', W, H)

def f04_table():
    """The parts of a table, on the Student table."""
    W, H = 900, 400
    cols = ['ID', 'Name', 'Roll', 'Class', 'DOB']
    cw = [90, 210, 80, 80, 140]
    rows = [(9001, 'Md. Aminul Islam', 1, 9, '02/04/2005'), (6005, 'Md. Saiful Islam', 12, 6, '13/06/2008'),
            (10012, 'Mostafa Omar', 45, 10, '27/11/2004')]
    x0, y0, rh = 150, 70, 46
    xs = [x0]
    for w in cw: xs.append(xs[-1] + w)
    tw = xs[-1] - x0
    rect(x0, y0, tw, rh, '#273E59', '#273E59', 0, 0)
    for j, c in enumerate(cols): Tb(xs[j] + cw[j] / 2, y0 + 30, c, 18, 'white')
    for i, r in enumerate(rows):
        y = y0 + rh * (i + 1)
        rect(x0, y, tw, rh, LGn if i == 0 else 'white', '#c5ced6', 0, 1.2)
        for j, v in enumerate(r):
            Tn(xs[j] + cw[j] / 2, y + 30, str(v), 17)
    # field (column) highlight: Name
    o.append(f'<rect x="{xs[1]}" y="{y0}" width="{cw[1]}" height="{rh * 4}" fill="none" stroke="{OR}" stroke-width="4" rx="4"/>')
    # value
    o.append(f'<rect x="{xs[3] + 4}" y="{y0 + rh * 3 + 4}" width="{cw[3] - 8}" height="{rh - 8}" fill="none" stroke="{PU}" stroke-width="3.4" rx="6"/>')
    # record (row)
    o.append(f'<rect x="{x0 - 4}" y="{y0 + rh}" width="{tw + 8}" height="{rh}" fill="none" stroke="{GR}" stroke-width="4" rx="4"/>')
    # header / body braces at left
    def brace(y1, y2, label, sub, c):
        P([(x0 - 22, y1 + 2), (x0 - 32, y1 + 2), (x0 - 32, y2 - 2), (x0 - 22, y2 - 2)], c, 3)
        Tb(x0 - 42, (y1 + y2) / 2 + 2, label, 17, c, 'end'); Tn(x0 - 42, (y1 + y2) / 2 + 22, sub, 14, '#5a6773', 'end')
    brace(y0, y0 + rh, 'Header', 'column names', SLd)
    brace(y0 + rh, y0 + rh * 4, 'Body', 'the rows', SLd)
    # labels
    Tb(xs[1] + cw[1] / 2, y0 - 34, 'Field = column = attribute', 18, OR)
    P([(xs[1] + cw[1] / 2, y0 - 26), (xs[1] + cw[1] / 2, y0 - 4)], OR, 3)
    yb = y0 + rh * 4
    Tb(xs[-1] + 14, y0 + rh * 1.5 + 6, 'Record = row', 17, GR, 'start')
    Tn(xs[-1] + 14, y0 + rh * 1.5 + 28, '= entity', 15, GR, 'start')
    Tn(xs[-1] + 14, y0 + rh * 1.5 + 48, '(one student)', 15, GR, 'start')
    AR(xs[3] + cw[3] / 2, yb + 46, xs[3] + cw[3] / 2, yb + 2, PU, 3.4, 12)
    Tb(xs[3] + cw[3] / 2, yb + 70, 'Value (attribute value): 10', 17, PU)
    Tb(450, yb + 130, 'The whole table = entity set (all the students)', 18, BL)
    save('ch6/04_table', W, H)

def f05_sql_work():
    """How SQL works: user -> command -> DBMS -> database -> result."""
    W, H = 900, 230
    person(80, 100, .9, BL); Tb(80, 180, 'User', 17, BL)
    rect(170, 60, 230, 80, AMl, AM, 10); TT(285, 95, 'SELECT Name', 16, AM); TT(285, 120, 'FROM Student;', 16, AM)
    Tb(285, 44, 'SQL command', 16, AM)
    AR(120, 100, 166, 100, IN, 4, 13)
    B(450, 60, 170, 80, LP, PU, 'DBMS', 'SQLite', z=18, c=PU)
    AR(400, 100, 446, 100, IN, 4, 13)
    database(760, 100, .9, SLd); Tb(760, 180, 'Database', 17, SLd)
    AR(620, 88, 712, 88, IN, 4, 13); Tn(666, 76, 'reads', 14)
    AR(712, 116, 620, 116, GR, 4, 13); Tn(666, 138, 'rows', 14, GR)
    P([(535, 140), (535, 205), (80, 205), (80, 190)], GR, 3.4)
    o.append(f'<path d="M80 186 L73 199 L87 199 Z" fill="{GR}"/>')
    Tb(300, 198, 'Result: a table of rows', 16, GR)
    save('ch6/05_sql_work', W, H)

def f06_sql_kinds():
    """The four kinds of SQL commands."""
    W, H = 900, 290
    B(330, 16, 240, 54, '#eef1f4', IN, 'SQL commands', z=20)
    kinds = [('DDL', 'Data Definition', 'the structure', ['CREATE', 'ALTER', 'DROP', '(TRUNCATE)'], BL, LB_),
             ('DML', 'Data Manipulation', 'the records', ['SELECT', 'INSERT', 'UPDATE', 'DELETE'], GR, LGn),
             ('DCL', 'Data Control', 'who may do what', ['GRANT', 'REVOKE'], OR, LO),
             ('TCL', 'Transaction Control', 'save or undo', ['COMMIT', 'ROLLBACK', 'SAVEPOINT'], PU, LP)]
    for i, (k, full, what, cmds, c, f) in enumerate(kinds):
        x = 22 + i * 220
        P([(450, 70), (450, 88), (x + 98, 88), (x + 98, 102)], '#7b8794', 2.4)
        rect(x, 102, 196, 172, f, c, 10)
        Tb(x + 98, 130, k, 21, c); Tn(x + 98, 152, full, 14, IN); Tn(x + 98, 171, what, 14, '#5a6773')
        for j, cm in enumerate(cmds):
            TT(x + 98, 196 + j * 18, cm, 15, c)
    save('ch6/06_sql_kinds', W, H)

def f07_edit_table():
    """DB Browser's Edit Table Definition dialog (drawn): the Student table."""
    W, H = 900, 410
    shadow(20, 14, 860, 382, 10)
    rect(20, 14, 860, 382, 'white', '#9aa6b2', 10, 1.6)
    o.append(f'<path d="M20 50 V24 A10 10 0 0 1 30 14 H870 A10 10 0 0 1 880 24 V50 Z" fill="#e9edf1"/>')
    Tb(450, 38, 'Edit table definition', 16, IN)
    Tn(40, 78, 'Table:', 15, IN, 'start'); rect(100, 60, 200, 26, 'white', '#9aa6b2', 3, 1.2); Tn(110, 79, 'Student', 15, IN, 'start')
    for k, (b, c) in enumerate([('Add', GR), ('Remove', RD), ('Move up', '#5a6773'), ('Move down', '#5a6773')]):
        rect(330 + k * 110, 60, 100, 26, '#f4f6f8', '#9aa6b2', 3, 1.2); Tn(380 + k * 110, 79, b, 14, c)
    hd = ['Name', 'Type', 'NN', 'PK', 'AI', 'U', 'Default', 'Check']
    xs = [40, 190, 330, 390, 450, 510, 570, 700, 860]
    y = 100
    rect(40, y, 820, 28, '#e9edf1', '#c5ced6', 0, 1)
    for j, h in enumerate(hd): Tb((xs[j] + xs[j + 1]) / 2, y + 19, h, 14, IN)
    data = [('ID', 'INTEGER', 1, 1, 0, 0), ('Name', 'TEXT', 1, 0, 0, 0), ('Roll', 'INTEGER', 0, 0, 0, 0),
            ('Class', 'INTEGER', 0, 0, 0, 0), ('DOB', 'TEXT', 0, 0, 0, 0)]
    for i, (n, t, nn, pk, ai, u) in enumerate(data):
        yy = y + 28 + i * 28
        rect(40, yy, 820, 28, LB_ if i == 0 else 'white', '#c5ced6', 0, 1)
        Tn(48, yy + 19, n, 14, IN, 'start'); Tn(198, yy + 19, t + '  ▾', 14, IN, 'start')
        for j, v in enumerate([nn, pk, ai, u]):
            cx = (xs[2 + j] + xs[3 + j]) / 2
            rect(cx - 8, yy + 6, 16, 16, 'white', '#7b8794', 2, 1.4)
            if v: P([(cx - 5, yy + 14), (cx - 1, yy + 19), (cx + 6, yy + 9)], GR, 2.6)
    ys = y + 28 + 5 * 28 + 12
    rect(40, ys, 820, 64, '#f8f9fa', '#c5ced6', 3, 1)
    TT(52, ys + 22, 'CREATE TABLE "Student" ("ID" INTEGER NOT NULL, "Name" TEXT NOT NULL,', 13, SLd, 'start', 'normal')
    TT(52, ys + 44, '  "Roll" INTEGER, "Class" INTEGER, "DOB" TEXT, PRIMARY KEY("ID"));', 13, SLd, 'start', 'normal')
    rect(690, ys + 76, 80, 26, '#f4f6f8', '#9aa6b2', 3, 1.2); Tn(730, ys + 94, 'OK', 14)
    rect(780, ys + 76, 80, 26, '#f4f6f8', '#9aa6b2', 3, 1.2); Tn(820, ys + 94, 'Cancel', 14)
    save('ch6/07_edit_table', W, H)

def f08_caesar():
    """Caesar cipher, shift 3."""
    W, H = 900, 250
    A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    cw = 29; x0 = 80
    Tb(x0 - 10, 52, 'Plain', 15, BL, 'end'); Tb(x0 - 10, 132, 'Cipher', 15, RD, 'end')
    for i, ch in enumerate(A):
        x = x0 + i * cw
        rect(x + 1, 30, cw - 2, 32, LB_, BL, 4, 1.4); Tb(x + cw / 2, 52, ch, 16, BL)
        rect(x + 1, 110, cw - 2, 32, LR, RD, 4, 1.4); Tb(x + cw / 2, 132, A[(i + 3) % 26], 16, RD)
        AR(x + cw / 2, 64, x + cw / 2, 106, '#9aa6b2', 1.8, 7)
    Tb(450, 178, 'Key = shift 3:  A → D,  B → E, ...,  X → A,  Y → B,  Z → C', 17, IN)
    TT(450, 214, 'ADNAN JAAMI  →  DGQDQ MDDPL', 21, IN)
    save('ch6/08_caesar', W, H)

def _crypt(name, sym):
    W, H = 900, 260
    doc(70, 110, .8, BL, ''); Tb(70, 180, 'Hello World', 15, BL); Tn(70, 200, 'plaintext', 14, '#5a6773')
    B(170, 80, 150, 60, LO, OR, 'Encrypt', z=17, c=OR)
    rect(370, 82, 160, 56, '#f4f6f8', '#7b8794', 8); TT(450, 116, 'X9#q@7Lm', 18, IN)
    Tn(450, 160, 'ciphertext (sent)', 14, '#5a6773')
    B(580, 80, 150, 60, LGn, GR, 'Decrypt', z=17, c=GR)
    doc(830, 110, .8, BL, ''); Tb(830, 180, 'Hello World', 15, BL); Tn(830, 200, 'plaintext', 14, '#5a6773')
    for a, b in [(112, 168), (320, 368), (530, 578), (730, 786)]: AR(a, 110, b, 110, IN, 3.4, 12)
    if sym:
        key(245, 210, .5, AM); key(655, 210, .5, AM)
        P([(245, 196), (245, 144)], AM, 2.4); P([(655, 196), (655, 144)], AM, 2.4)
        Tb(450, 216, 'the same secret key on both sides', 16, AM)
    else:
        key(245, 210, .5, BL); key(655, 210, .5, RD)
        P([(245, 196), (245, 144)], BL, 2.4); P([(655, 196), (655, 144)], RD, 2.4)
        Tb(245, 246, "receiver's PUBLIC key", 15, BL); Tb(655, 246, "receiver's PRIVATE key", 15, RD)
        Tn(450, 216, 'two different keys', 15, IN)
    save(name, W, H)
def f09_symmetric(): _crypt('ch6/09_symmetric', True)
def f10_asymmetric(): _crypt('ch6/10_asymmetric', False)

def f11_firewall():
    """CQ6: bank DBMS behind two firewalls with a DMZ."""
    W, H = 900, 230
    database(70, 100, .8, SLd); Tb(70, 170, 'DBMS', 16, SLd)
    rect(140, 70, 150, 60, '#eef1f4', '#7b8794', 8); Tb(215, 98, 'Internal', 15); Tb(215, 118, 'network', 15)
    def wall(x):
        for r in range(4):
            for k in range(2):
                rect(x + (k * 22 if r % 2 == 0 else k * 22 - 11 if k else 0), 60 + r * 20, 22 if not (r % 2 and k == 0) else 11, 20, '#f3c5c9', RD, 2, 1.4)
        Tb(x + 22, 160, 'Firewall', 15, RD)
    wall(320)
    rect(400, 50, 190, 100, LY, '#c99a06', 8); Tb(495, 74, 'DMZ', 17, '#8a6a04')
    server(495, 112, .5, '#8a6a04'); 
    wall(620)
    globe(800, 100, .8, BL); Tb(800, 170, 'Internet', 16, BL)
    for a, b in [(110, 138), (290, 318), (366, 398), (590, 618), (666, 756)]:
        P([(a, 100), (b, 100)], IN, 3)
    Tn(450, 210, 'A firewall checks every packet and lets only allowed traffic through; outsiders reach only the DMZ server.', 14)
    save('ch6/11_firewall', W, H)

def f12_index():
    """An index: the names in order, each with the row where it is."""
    W, H = 900, 300
    names = [('Fatema Raka', 1), ('Md. Aminul Islam', 4), ('Md. Saiful Islam', 2), ('Mostafa Omar', 5), ('Sayeda Sharmin', 3)]
    rows = [(1, 3015, 'Fatema Raka'), (2, 6005, 'Md. Saiful Islam'), (3, 6054, 'Sayeda Sharmin'), (4, 9001, 'Md. Aminul Islam'), (5, 10012, 'Mostafa Omar')]
    Tb(150, 30, 'Index idx_name (sorted)', 17, AM)
    Tb(650, 30, 'Table Student (order not changed)', 17, SLd)
    for i, (n, r) in enumerate(names):
        y = 50 + i * 44
        rect(40, y, 220, 38, AMl, AM, 4, 1.6); Tn(52, y + 25, n, 15, IN, 'start')
        rect(266, y, 44, 38, 'white', AM, 4, 1.6); Tb(288, y + 25, str(r), 15, AM)
    for i, (k, idn, n) in enumerate(rows):
        y = 50 + i * 44
        rect(480, y, 44, 38, '#eef1f4', SL, 4, 1.4); Tn(502, y + 25, str(k), 14, '#7b8794')
        rect(524, y, 330, 38, 'white', SL, 4, 1.4); Tn(536, y + 25, f'{idn}   {n}', 15, IN, 'start')
    for i, (n, r) in enumerate(names):
        P([(312, 69 + i * 44), (476, 69 + (r - 1) * 44)], AM, 2.2)
    Tn(450, 286, 'To find a name, SQLite searches the short sorted index, then jumps to the row.', 15)
    save('ch6/12_index', W, H)

FIGS = {k[1:]: v for k, v in globals().items() if k.startswith('f') and k[1:3].isdigit()}
if __name__ == '__main__':
    for n, f in FIGS.items():
        if not sys.argv[1:] or any(a in n for a in sys.argv[1:]):
            f()
