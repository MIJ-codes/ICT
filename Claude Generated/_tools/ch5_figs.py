# Figures of Chapter 5 (Programming Language). Run: python _tools/ch5_figs.py [name ...]
# One function per figure; each saves Figures/ch5/NN_name.svg/.pdf/.png. Look at the PNG after a change.
# (The flowcharts of the C programs are not here: _tools/c5.py draws them in TikZ.)
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from figlib import *
from icons import *
from icons import _g, _e, _r, _c, _p, _t

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def TT(x, y, s, z=19, c=IN, a='middle', b='bold'):
    o.append(f'<text x="{x}" y="{y}" font-family="Consolas, DejaVu Sans Mono, monospace" font-size="{z}" '
             f'font-weight="{b}" fill="{c}" text-anchor="{a}" xml:space="preserve">{esc(s)}</text>')
def Tn(x, y, s, z=17, c=IN, a='middle'): T(x, y, esc(s), z, c, a, 'normal')
def Tb(x, y, s, z=19, c=IN, a='middle'): T(x, y, esc(s), z, c, a, 'bold')
LY_ = '#fff8dc'; YL = '#c99a06'

# ---- extra icons for this chapter --------------------------------------------------------------
def chip(x, y, s, c, label='CPU'):
    _g(x, y, s)
    for k in range(5):
        _r(22 + k * 13, 6, 5, 12, c); _r(22 + k * 13, 82, 5, 12, c)
        _r(6, 22 + k * 13, 12, 5, c); _r(82, 22 + k * 13, 12, 5, c)
    _r(16, 16, 68, 68, c, 8); _r(24, 24, 52, 52, 'white', 5)
    _t(50, 57, label, 17, c)
    _e()
def keyboard(x, y, s, c):
    _g(x, y, s)
    _r(4, 28, 92, 46, c, 8)
    for r in range(3):
        for k in range(8 - (r == 2) * 4):
            _r(10 + k * 10.6 + (r == 2) * 21, 34 + r * 12, 8, 8, 'white', 2)
    _e()
def ram(x, y, s, c):
    _g(x, y, s)
    _r(4, 30, 92, 36, c, 4)
    for k in range(4):
        _r(12 + k * 21, 36, 15, 18, 'white', 2)
    for k in range(10):
        _r(9 + k * 8.6, 66, 5, 8, YL)
    _e()
def gear(x, y, s, c):
    _g(x, y, s)
    import math
    pts = []
    for k in range(16):
        a = k * math.pi / 8
        r = 44 if k % 2 == 0 else 34
        pts.append((50 + r * math.cos(a), 50 + r * math.sin(a)))
    _p('M' + ' L'.join(f'{px:.1f} {py:.1f}' for px, py in pts) + ' Z', c)
    _c(50, 50, 15, 'white')
    _e()
def terminal(x, y, w, h, lines, title='Terminal'):
    shadow(x, y, w, h, 8)
    _r(x, y, w, h, '#1e1e1e', 8); _r(x, y, w, 24, '#3a3a3a', 8); _r(x, y + 14, w, 10, '#3a3a3a')
    _c(x + 14, y + 12, 4.5, '#ef5f57'); _c(x + 28, y + 12, 4.5, '#f6be2f'); _c(x + 42, y + 12, 4.5, '#2ac840')
    _t(x + w / 2, y + 17, title, 12, '#d0d0d0', 'normal')
    for i, (s, c) in enumerate(lines):
        TT(x + 12, y + 48 + i * 22, s, 15, c, 'start', 'normal')

# ---- figures -----------------------------------------------------------------------------------
def computer():
    W, H = 900, 400
    card(20, 130, 180, 150, LO, OR); keyboard(110, 185, .9, OR); Tb(110, 255, 'Input unit', 18, OR)
    Tn(110, 300, 'keyboard, mouse,', 15, OR); Tn(110, 320, 'scanner, OMR', 15, OR)
    card(700, 130, 180, 150, LGn, GR); monitor(790, 190, .78, GR); Tb(790, 255, 'Output unit', 18, GR)
    Tn(790, 300, 'monitor, printer,', 15, GR); Tn(790, 320, 'speaker', 15, GR)
    card(270, 20, 360, 260, LB_, BL)
    chip(330, 95, .8, BL); Tb(470, 55, 'CPU (processor)', 20, BL, 'middle')
    for i, (t, d) in enumerate((('Control Unit (CU)', 'controls every part'), ('ALU', 'calculates, compares'), ('Registers', 'tiny, fastest memory'))):
        rect(395, 76 + i * 60, 215, 50, 'white', BL, 8)
        Tb(502, 98 + i * 60, t, 16, BL); Tn(502, 117 + i * 60, d, 13, IN)
    Tn(330, 165, 'the brain of', 14, BL); Tn(330, 182, 'the computer', 14, BL)
    card(300, 310, 300, 76, LP, PU); ram(355, 347, .7, PU); Tb(470, 343, 'Memory (RAM)', 18, PU); Tn(470, 366, 'program and data', 14, PU)
    AR(200, 205, 266, 205, IN, 4, 12); AR(632, 205, 698, 205, IN, 4, 12)
    AR(430, 282, 430, 306, PU, 4, 11); AR(470, 306, 470, 284, PU, 4, 11)
    save('ch5/01_computer', W, H)

def memory():
    # narrow (drawn to stand beside the text): the pyramid, "faster" at the top left, "bigger" at the bottom right
    W, H = 560, 410
    lv = [('Registers', 'inside the CPU', RD, LR), ('Cache', 'level 1, 2, 3', OR, LO), ('RAM', 'main memory', BL, LB_),
          ('Virtual memory', 'part of the hard disk', PU, LP)]
    top, cx = 66, 280
    for i, (t, d, c, f) in enumerate(lv):
        y1 = top + i * 72; y2 = y1 + 72
        hw1 = 62 + i * 40; hw2 = hw1 + 40
        o.append(f'<path d="M{cx-hw1} {y1} L{cx+hw1} {y1} L{cx+hw2} {y2} L{cx-hw2} {y2} Z" fill="{f}" stroke="{c}" stroke-width="2.4"/>')
        Tb(cx, y1 + 34, t, 19, c); Tn(cx, y1 + 56, d, 14, c)
    AR(40, 354, 40, 76, RD, 4, 13); Tb(40, 30, 'faster', 17, RD); Tn(40, 50, 'costlier', 15, RD)
    AR(520, 66, 520, 344, PU, 4, 13); Tb(520, 374, 'bigger', 17, PU); Tn(520, 394, 'cheaper', 15, PU)
    save('ch5/02_memory', W, H)

def generations():
    W, H = 900, 430
    gs = [('1GL', 'Machine language', '0 and 1', '1945', RD, LR),
          ('2GL', 'Assembly language', 'ADD, SUB, MUL', '1950', OR, LO),
          ('3GL', 'High-level language', 'C, BASIC, FORTRAN', '1960', BL, LB_),
          ('4GL', 'Very high-level', 'SQL, NOMAD, RPG III', '1970', GR, LGn),
          ('5GL', 'Natural language', 'Prolog, OPS5, Mercury', '1980', PU, LP)]
    for i, (g, n, ex, yr, c, f) in enumerate(gs):
        x = 20 + i * 172; y = 262 - i * 55
        card(x, y, 160, 108, f, c, 10)
        badge(x + 36, y + 20, g, c, 15); Tn(x + 128, y + 26, yr, 14, c)
        Tb(x + 80, y + 58, n, 14.5, c); Tn(x + 80, y + 84, ex, 12.5, IN)
    P([(20, 418), (880, 418)], LG, 2)
    Tb(186, 402, 'LOW-LEVEL (machine-near)', 15, RD); Tb(700, 402, 'HIGH-LEVEL (human-near)', 15, GR)
    AR(60, 140, 360, 40, LG, 3, 11); Tn(150, 70, 'easier for people', 15, IN)
    save('ch5/03_generations', W, H)

def translators():
    W, H = 900, 400
    rows = [('Assembly program', 'Assembler', 'Machine code', 'mnemonics → 0 and 1', OR, LO),
            ('High-level program', 'Compiler', 'Object program', 'the WHOLE program at once, then runs', BL, LB_),
            ('High-level program', 'Interpreter', 'runs at once', 'ONE line at a time, stops at an error', GR, LGn)]
    for i, (a, b, c_, d, c, f) in enumerate(rows):
        y = 20 + i * 128
        doc(80, y + 48, .7, c, '.c' if i else '.asm'); Tb(80, y + 108, a, 14, c)
        card(330, y + 14, 220, 70, f, c); gear(372, y + 49, .45, c); Tb(470, y + 56, b, 20, c)
        AR(130, y + 49, 324, y + 49, c, 4, 12); AR(556, y + 49, 700, y + 49, c, 4, 12)
        if i < 2:
            doc(760, y + 48, .7, c, '01')
        else:
            monitor(760, y + 46, .62, c)
        Tb(760, y + 108, c_, 14, c); Tn(440, y + 108, d, 14, IN)
    save('ch5/04_translators', W, H)

def dev_steps():
    # narrow: the seven steps in one column, one after the other
    st = [('Problem specification', 'what is given, what is wanted', OR),
          ('Problem analysis', 'break it into small parts', RD),
          ('Program design', 'algorithm, flowchart', PU),
          ('Program development', 'write the code', BL),
          ('Program implementation', 'test, debug, run', GR),
          ('Documentation', 'write it all down', OR),
          ('Program maintenance', 'fix and update later', BL)]
    W, H = 380, 20 + 7 * 50 + 6 * 22
    for i, (t, d, c) in enumerate(st):
        x = 20; y = 10 + i * 72
        card(x, y, 340, 50, 'white', c, 8)
        N(x + 26, y + 25, str(i + 1), c); Tb(x + 52, y + 22, t, 16, c, 'start'); Tn(x + 52, y + 41, d, 13, IN, 'start')
        if i < 6: AR(x + 170, y + 52, x + 170, y + 70, LG, 3, 9)
    save('ch5/05_dev_steps', W, H)

def ipo():
    W, H = 900, 220
    items = [('Input', 'a = 10, b = 20', OR, LO), ('Processing', 'sum = a + b', BL, LB_), ('Output', 'sum = 30', GR, LGn)]
    for i, (t, ex, c, f) in enumerate(items):
        x = 30 + i * 300
        card(x, 30, 240, 150, f, c)
        if i == 0: keyboard(x + 120, 80, .7, c)
        if i == 1: gear(x + 120, 78, .5, c)
        if i == 2: monitor(x + 120, 80, .6, c)
        Tb(x + 120, 135, t, 20, c); TT(x + 120, 163, ex, 16, IN)
        if i < 2: AR(x + 244, 105, x + 296, 105, IN, 4, 12)
    save('ch5/06_ipo', W, H)

def waterfall():
    W, H = 900, 380
    st = [('Requirement analysis', '20–40%', OR), ('System design', '', RD), ('Coding', '30–40%', PU),
          ('Testing', '20–40%', BL), ('Deployment', '', GR), ('Maintenance', '', OR)]
    for i, (t, pc, c) in enumerate(st):
        x = 20 + i * 132; y = 20 + i * 56
        card(x, y, 200, 46, 'white', c, 8); Tb(x + 100, y + 29, t, 15, c)
        if i < 5:
            P([(x + 200, y + 23), (x + 222, y + 23), (x + 222, y + 50)], c, 3); AR(x + 222, y + 46, x + 222, y + 54, c, 3, 9)
    Tb(20, 300, 'Time spent:', 16, IN, 'start')
    Tn(20, 324, 'requirements 20–40%, design and coding 30–40%, testing and deployment 20–40%', 15, IN, 'start')
    Tn(20, 350, 'One phase must finish before the next one starts. Going back is hard.', 15, IN, 'start')
    save('ch5/07_waterfall', W, H)

def c_build():
    W, H = 900, 320
    doc(70, 80, .8, BL, '.c'); Tb(70, 150, 'sum.c', 16, BL); Tn(70, 170, 'source program', 13, IN)
    card(160, 46, 150, 68, LB_, BL); Tb(235, 86, 'Compiler', 18, BL)
    doc(390, 80, .8, PU, '.obj'); Tb(390, 150, 'sum.obj', 16, PU); Tn(390, 170, 'object program', 13, IN)
    card(470, 46, 140, 68, LP, PU); Tb(540, 86, 'Linker', 18, PU)
    book(540, 200, .55, OR); Tn(540, 250, 'library (stdio)', 13, OR); AR(540, 172, 540, 118, OR, 3, 10)
    doc(690, 80, .8, GR, '.exe'); Tb(690, 150, 'sum.exe', 16, GR); Tn(690, 170, 'runs on the PC', 13, IN)
    AR(112, 80, 156, 80, IN, 4, 11); AR(312, 80, 348, 80, IN, 4, 11); AR(432, 80, 466, 80, IN, 4, 11); AR(612, 80, 648, 80, IN, 4, 11)
    Tn(235, 140, 'checks syntax errors', 13, BL)
    terminal(740, 196, 150, 104, [('Enter a, b:', '#e6e6e6'), ('5 6', '#f5d76e'), ('Sum = 11', '#e6e6e6')], 'Run')
    AR(735, 120, 780, 184, GR, 3.4, 11)
    Tn(20, 300, 'Code::Blocks: F9 = build and run. Turbo C: Alt+F9 = compile, Ctrl+F9 = run.', 14, IN, 'start')
    save('ch5/08_c_build', W, H)

def c_structure():
    W, H = 900, 470
    code = [('/* Area of a circle */', '#5f6f7e', 'Documentation section', 'comments'),
            ('#include <stdio.h>', BL, 'Link section', 'header files'),
            ('#define PI 3.1416', BL, 'Definition section', 'named constants'),
            ('float area(float r);', PU, 'Global declaration', 'prototypes, globals'),
            ('int main()', RD, 'main() function', 'starts here'),
            ('{', IN, '', ''), ('    float r, a;', IN, '  declaration part', ''),
            ('    scanf("%f", &r);', IN, '  execution part', ''), ('    a = area(r);', IN, '', ''),
            ('    printf("%f", a);', IN, '', ''), ('    return 0;', IN, '', ''), ('}', IN, '', ''),
            ('float area(float r)', GR, 'Sub-function section', 'user-defined functions'),
            ('{', IN, '', ''), ('    return PI * r * r;', IN, '', ''), ('}', IN, '', '')]
    shadow(20, 14, 420, 444, 8); rect(20, 14, 420, 444, '#fbfcfe', LG, 8)
    for i, (s, c, lab, d) in enumerate(code):
        y = 42 + i * 26.5
        TT(36, y, s, 16, c, 'start', 'bold' if c != IN else 'normal')
        if lab and not lab.startswith('  '):
            AR(450, y - 5, 500, y - 5, c if c != IN else LG, 2.6, 9)
            Tb(508, y, lab, 15.5, c, 'start'); Tn(508 + len(lab) * 9.6 + 8, y, '(' + d + ')', 13, IN, 'start')
    P([(452, 160), (462, 160), (462, 344), (452, 344)], RD, 2.4)
    Tn(508, 246, 'declaration part: variables', 13, RD, 'start'); Tn(508, 264, 'execution part: statements', 13, RD, 'start')
    save('ch5/09_c_structure', W, H)

def variable():
    W, H = 900, 262
    Tb(30, 36, 'int age = 17;', 20, IN, 'start')
    Tn(240, 36, 'asks for a box in RAM that holds one int, names it age and puts 17 in it', 15, IN, 'start')
    for i in range(6):
        x = 60 + i * 130
        c = BL if i == 2 else LG
        card(x, 80, 120, 80, LB_ if i == 2 else 'white', c, 8)
        Tn(x + 60, 186, f'{1000 + i * 4}', 14, IN)
        if i == 2:
            TT(x + 60, 130, '17', 26, BL); Tb(x + 60, 74, 'age', 17, BL)
    Tn(60, 214, 'address (where the box is)', 14, IN, 'start')
    Tn(460, 248, 'name = age      value = 17      type = int (4 bytes)      address = &age', 15, BL)
    save('ch5/10_variable', W, H)

def array1d():
    W, H = 900, 250
    Tb(30, 36, 'int roll[5] = {6, 3, 4, 5, 9};', 20, IN, 'start')
    Tn(430, 36, 'five int boxes side by side, one name: roll', 15, IN, 'start')
    vals = [6, 3, 4, 5, 9]
    for i in range(5):
        x = 120 + i * 135
        card(x, 80, 125, 80, LB_ if i == 2 else 'white', BL if i == 2 else LG, 8)
        TT(x + 62, 132, str(vals[i]), 26, BL if i == 2 else IN)
        TT(x + 62, 190, f'roll[{i}]', 17, BL if i == 2 else IN)
        Tn(x + 62, 214, f'index {i}', 14, IN)
    Tn(450, 242, 'the index starts at 0: the last box is roll[4]; there is no roll[5]', 15, BL)
    save('ch5/11_array1d', W, H)

def array2d():
    W, H = 900, 330
    Tb(30, 36, 'int marks[3][4];', 20, IN, 'start')
    Tn(250, 36, '3 rows x 4 columns = 12 boxes', 15, IN, 'start')
    for j in range(4):
        TT(250 + j * 150 + 70, 78, f'column {j}', 15, IN)
    for i in range(3):
        TT(170, 120 + i * 70 + 8, f'row {i}', 15, IN, 'end')
        for j in range(4):
            x, y = 250 + j * 150, 90 + i * 70
            hit = (i, j) == (1, 2)
            card(x, y, 140, 60, LB_ if hit else 'white', BL if hit else LG, 8)
            TT(x + 70, y + 37, f'[{i}][{j}]', 17, BL if hit else IN)
    Tn(450, 322, 'marks[1][2]: row 1, column 2 (the first number is always the row)', 15, BL)
    save('ch5/12_array2d', W, H)

ALL = [computer, memory, generations, translators, dev_steps, ipo, waterfall, c_build, c_structure, variable,
       array1d, array2d]
if __name__ == '__main__':
    want = sys.argv[1:]
    for fn in ALL:
        if not want or fn.__name__ in want:
            fn()
