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

FIGS = {k[1:]: v for k, v in globals().items() if k.startswith('f') and k[1:3].isdigit()}
if __name__ == '__main__':
    for n, f in FIGS.items():
        if not sys.argv[1:] or any(a in n for a in sys.argv[1:]):
            f()
