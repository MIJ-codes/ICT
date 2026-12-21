# Chapter 5 programs: one file per program in _tools/c/*.c, with a header that holds the title,
# the input typed at the console and the program's flow. This script
#   1. compiles and runs every program with gcc (input echoed, as a console shows it),
#   2. writes the ALGORITHM and the FLOWCHART (TikZ) from the same flow, so the two always agree,
#   3. writes Figures/ch5/gen/<name>.tex, which the chapter puts in with \cprog{<name>}.
# Usage: python _tools/c5.py [name ...]        (no name = every program)
#
# Header (a C comment at the very top of the .c file, removed from the printed code):
# /*@
# title: Sum of 1 + 2 + ... + n
# input: 5                      (one line per input line; several input: lines allowed)
# share: sum_n_for              (optional: same algorithm and flowchart as that program;
# variant: while loop            this code is shown with it, under the label given here)
# flow:
#   in n                        Input n            (parallelogram)
#   set sum = 0, i = 1          Set sum = 0, i = 1 (rectangle)
#   while i <= n                pre-test loop      (diamond, Yes goes down, No goes out right)
#     set sum = sum + i
#     set i = i + 1
#   out sum                     Print sum          (parallelogram)
# @*/
# Other flow words: proc <free text>, call <text> (predefined process), if/elif/else <cond>,
# do ... while <cond> (post-test loop: 'while' on the line after the do block, same indent),
# forever (loop with no test, left by break), break, continue.
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDIR = os.path.join(ROOT, '_tools', 'c')
GEN = os.path.join(ROOT, 'Figures', 'ch5', 'gen')
GCC = 'gcc'
CHARTS = os.path.join(GEN, 'charts')
_chart_jobs = []

def chart(key, tz):
    # Each flowchart is compiled once into its own PDF (Figures/ch5/gen/charts/KEY.pdf) and included as a
    # picture: 60 shadowed TikZ charts made every chapter build take minutes. Recompiled only when changed.
    os.makedirs(CHARTS, exist_ok=True)
    doc = ('% made by _tools/c5.py: do not edit\n\\documentclass[11pt, border=2pt]{standalone}\n'
           '\\usepackage[T1]{fontenc}\n\\usepackage{amssymb}\n\\usepackage{tikz}\n'
           '\\usetikzlibrary{shapes, arrows.meta, shadows}\n\\input{style/c5chart.tex}\n'
           '\\begin{document}\n\\begin{tikzpicture}[c5chart]\n' + tz + '\n\\end{tikzpicture}\n\\end{document}\n')
    tf = os.path.join(CHARTS, key + '.tex')
    old = open(tf, encoding='utf-8').read() if os.path.exists(tf) else None
    if old != doc or not os.path.exists(os.path.join(CHARTS, key + '.pdf')):
        open(tf, 'w', encoding='utf-8').write(doc)
        _chart_jobs.append(key)
    return 'Figures/ch5/gen/charts/' + key + '.pdf'

def compile_charts():
    from concurrent.futures import ThreadPoolExecutor
    def one(key):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', '-output-directory',
                            CHARTS, os.path.join(CHARTS, key + '.tex')], cwd=ROOT, capture_output=True, text=True)
        return key, r.returncode
    with ThreadPoolExecutor(6) as ex:
        for key, rc in ex.map(one, _chart_jobs):
            if rc:
                raise SystemExit(f'chart {key}: pdflatex failed, see {os.path.join(CHARTS, key + ".log")}')
    if _chart_jobs:
        print(f'compiled {len(_chart_jobs)} chart(s)')
    _chart_jobs.clear()

# ---------------------------------------------------------------- reading a program file
def read_prog(path):
    src = open(path, encoding='utf-8').read()
    m = re.match(r'\s*/\*@(.*?)@\*/\s*\n', src, re.S)
    if not m:
        raise SystemExit(f'{path}: no /*@ header')
    head, code = m.group(1), src[m.end():]
    meta = {'input': [], 'run': [], 'flow': [], 'alg': []}
    key = None
    for line in head.split('\n'):
        mm = re.match(r'(\w+):\s?(.*)$', line.strip()) if not line.startswith('  ') else None
        if mm and mm.group(1) in ('title', 'input', 'run', 'share', 'variant', 'flow', 'alg', 'side', 'note', 'scale'):
            key, val = mm.group(1), mm.group(2)
            if key == 'input':
                meta['input'].append(val)
            elif key == 'run':              # one separate run of the program; '|' splits input lines
                meta['run'].append(val.split('|'))
            elif key in ('flow', 'alg'):
                if val.strip():
                    meta[key].append(val)
            else:
                meta[key] = val.strip()
        elif key in ('flow', 'alg') and line.strip():
            meta[key].append(line.rstrip())
    meta['name'] = os.path.splitext(os.path.basename(path))[0]
    meta['code'] = code.rstrip() + '\n'
    return meta

# ---------------------------------------------------------------- flow parser -> tree
class N:  # one flow item
    def __init__(self, kind, text='', kids=None):
        self.kind, self.text, self.kids = kind, text, kids or []
        self.alts = []   # ladder: list of (cond, [items]); else in self.kids

def parse_flow(lines):
    rows = []
    for l in lines:
        ind = len(l) - len(l.lstrip(' '))
        rows.append((ind, l.strip()))
    base = min(i for i, _ in rows)
    rows = [((i - base) // 2, t) for i, t in rows]
    pos = 0
    def block(level):
        nonlocal pos
        items = []
        while pos < len(rows):
            lev, t = rows[pos]
            if lev < level:
                break
            if lev > level:
                raise SystemExit(f'bad indent at: {t}')
            word, _, rest = t.partition(' ')
            pos += 1
            if word in ('if', 'while', 'forever', 'do'):
                kids = block(level + 1)
                if word == 'if':
                    n = N('if')
                    n.alts.append((rest, kids))
                    while pos < len(rows) and rows[pos][0] == level and rows[pos][1].split(' ')[0] in ('elif', 'else'):
                        w2, _, r2 = rows[pos][1].partition(' ')
                        pos += 1
                        k2 = block(level + 1)
                        if w2 == 'elif':
                            n.alts.append((r2, k2))
                        else:
                            n.kids = k2
                    items.append(n)
                elif word == 'do':
                    if not (pos < len(rows) and rows[pos][0] == level and rows[pos][1].startswith('while ')):
                        raise SystemExit('do block without its while line')
                    cond = rows[pos][1][6:]
                    pos += 1
                    items.append(N('dowhile', cond, kids))
                else:
                    items.append(N(word, rest, kids))
            else:
                items.append(N(word, rest))
        return items
    return fix_jumps(block(0))

def fix_jumps(items):
    # 'if C: ... break/continue' followed by more statements: the rest runs only when C is false,
    # so it is moved into the else part. That is exactly the flow of the C program.
    out = []
    for i, n in enumerate(items):
        for _, ks in n.alts:
            ks[:] = fix_jumps(ks)
        n.kids = fix_jumps(n.kids)
        if n.kind == 'if' and len(n.alts) == 1 and not n.kids and n.alts[0][1] \
                and n.alts[0][1][-1].kind in ('break', 'continue'):
            rest = items[i + 1:]
            tail = []
            while rest and rest[-1].kind == 'next':
                tail.insert(0, rest.pop())
            if rest:
                n.kids = fix_jumps(rest)
                out.append(n)
                out.extend(tail)
                return out
        out.append(n)
    return out

# ---------------------------------------------------------------- text helpers
def tex(s):
    s = s.replace('\\', r'\textbackslash{}')
    for a, b in (('{', r'\{'), ('}', r'\}'), ('%', r'\%'), ('&&', ' and '), ('||', ' or '), ('&', r'\&'),
                 ('#', r'\#'), ('_', r'\_'), ('$', r'\$'), ('^', r'\^{}'), ('~', r'\~{}')):
        s = s.replace(a, b)
    s = s.replace('<=', '$\\le$').replace('>=', '$\\ge$').replace('!=', '$\\ne$')
    s = s.replace('"', "\\textquotedbl{}")
    return re.sub(r'\s+', ' ', s).strip()

def dlines(cnd):     # a condition may be split into two lines with //
    return [x.strip() for x in cnd.split('//')]
def dtex(cnd):
    return r' \\ '.join(tex(x) for x in dlines(cnd))
def dsize(cnd):     # (width, height) of a decision diamond
    ls = dlines(cnd)
    m = max(vis_len(x) for x in ls)
    if len(ls) == 1:
        return max(2.6, m * CW * 1.45 + 0.7), DH
    return max(2.6, m * CW * 1.8 + 0.6), 1.6
def vis_len(s):  # rough width of text in characters
    s = s.replace('<=', '<').replace('>=', '>').replace('!=', '!').replace('&&', 'and').replace('||', 'or')
    return len(s)

def label(n):
    t = n.text
    if n.kind == 'in':
        return 'Input ' + t
    if n.kind == 'out':
        return 'Print ' + t
    return t

def alg_text(n):
    t = n.text
    return {'in': 'Input ' + t + '.', 'out': 'Print ' + t + '.', 'set': 'Set ' + t + '.', 'next': 'Set ' + t + '.',
            'proc': t[0].upper() + t[1:] + ('' if t.endswith('.') else '.'), 'call': t + '.'}[n.kind]

# ---------------------------------------------------------------- flowchart layout
CW = 0.155      # cm per character (\footnotesize)
GAP = 0.4       # arrow between two boxes
NH = 0.64       # height of a box (style c5base: minimum height=6.4mm)
DH = 1.1        # height of a diamond
LANE = 0.5      # side lane distance
STUB = 0.3

class Ctx:
    def __init__(self):
        self.out = []
        self.exit_x = None      # right lane of the loop a 'break' leaves to
        self.breaks = []        # y of each break stub (for the dots)
    def w(self, s):
        self.out.append(s)

def f(v):
    return f'{v:.2f}'

def line(c, pts, arrow=False):
    c.w(r'\draw[%s] %s;' % ('c5ar' if arrow else 'c5ln', ' -- '.join(f'({f(x)},{f(y)})' for x, y in pts)))

def dot(c, x, y):
    c.w(r'\fill[c5dot] (%s,%s) circle (1.6pt);' % (f(x), f(y)))

def lab(c, x, y, t, anchor):
    c.w(r'\node[c5lab, anchor=%s] at (%s,%s) {%s};' % (anchor, f(x), f(y), t))

class Box:
    entry_dot = False
    def __init__(self, n):
        self.n = n
        t = label(n) if n.kind not in ('start', 'stop') else n.text
        self.t = t
        k = n.kind
        extra = {'in': 1.0, 'out': 1.0, 'call': 0.6}.get(k, 0.45)
        self.W = max(2.2 if k in ('start', 'stop') else 2.4, vis_len(t) * CW + extra)
        if k in ('start', 'stop'):
            self.W = 2.0
        self.L = self.R = self.W / 2
        self.H = NH
        self.ends_break = False
    def draw(self, c, x, y):
        style = {'start': 'c5t', 'stop': 'c5t', 'in': 'c5io', 'out': 'c5io', 'set': 'c5p', 'next': 'c5p',
                 'proc': 'c5p', 'call': 'c5c'}[self.n.kind]
        c.w(r'\node[%s, minimum width=%scm] at (%s,%s) {%s};' % (style, f(self.W - (0.5 if style == 'c5io' else 0)),
                                                              f(x), f(y - self.H / 2), tex(self.t)))
        return y - self.H

class Seq:
    entry_dot = False
    def __init__(self, items):
        self.items = [make(n) for n in items if n.kind not in ('break', 'continue')]
        self.ends_break = bool(items) and items[-1].kind == 'break'
        self.L = max([b.L for b in self.items] + [0])
        self.R = max([b.R for b in self.items] + [0])
        self.H = sum(b.H for b in self.items) + GAP * max(0, len(self.items) - 1)
    def draw(self, c, x, y):
        for i, b in enumerate(self.items):
            if i:
                line(c, [(x, y), (x, y - GAP)], arrow=not b.entry_dot)
                y -= GAP
            y = b.draw(c, x, y)
        return y

class Ladder:
    entry_dot = False
    def __init__(self, n):
        self.conds = [(cnd, Seq(ks)) for cnd, ks in n.alts]
        self.els = Seq(n.kids) if n.kids else None
        self.dw = [dsize(cnd)[0] for cnd, _ in self.conds]
        self.dh = [dsize(cnd)[1] for cnd, _ in self.conds]
        acts = [a for _, a in self.conds if a.items]
        # the Yes column must clear the diamonds and the whole else part below them (a nested if there spreads right)
        clear = max(max(self.dw) / 2, self.els.R if self.els else 0)
        self.xa = clear + 0.55 + max([a.L for a in acts] + [0])
        right = max([self.xa + a.R for a in acts] + [max(self.dw) / 2])
        self.xl = right + LANE
        self.L = max([w / 2 for w in self.dw] + ([self.els.L] if self.els else []))
        self.R = self.xl
        self.H = self.layout(0)
        self.ends_break = False
    def layout(self, y0):
        # vertical positions, relative to the top y0
        self.rows = []
        yc = y0 - self.dh[0] / 2
        last_bottom = None
        for k, (cnd, a) in enumerate(self.conds):
            if last_bottom is not None:
                yc = min(yc, last_bottom - 0.55 - 0.0)
            top = yc - 0.5
            bot = top - a.H if a.items else yc
            self.rows.append((yc, top, bot))
            last_bottom = (bot - STUB) if a.items else yc + 0.2
            if k + 1 < len(self.conds):
                yc = yc - self.dh[k] / 2 - GAP - self.dh[k + 1] / 2
        ylast = self.rows[-1][0] - self.dh[-1] / 2
        ybot = ylast
        if self.els:
            ybot = ylast - GAP - self.els.H
        lane_low = min([r[2] - STUB for r, (_, a) in zip(self.rows, self.conds) if a.items] + [self.rows[0][0]])
        self.yj = min(ybot, lane_low) - 0.4
        return y0 - self.yj
    def draw(self, c, x, y):
        self.layout(y)
        merges = []
        for k, ((cnd, a), (yc, top, bot), w) in enumerate(zip(self.conds, self.rows, self.dw)):
            h = self.dh[k]
            if k:
                pyc, ph = self.rows[k - 1][0], self.dh[k - 1]
                line(c, [(x, pyc - ph / 2), (x, yc + h / 2)], arrow=True)
                lab(c, x + 0.08, pyc - ph / 2 - 0.05, 'No', 'north west')
            c.w(r'\node[c5d, aspect=%s, minimum width=%scm, minimum height=%scm] at (%s,%s) {%s};' %
                (f(w / h), f(w), f(h), f(x), f(yc), dtex(cnd)))
            lab(c, x + w / 2 + 0.05, yc + 0.03, 'Yes', 'south west')
            if a.items:
                line(c, [(x + w / 2, yc), (x + self.xa, yc), (x + self.xa, top)], arrow=True)
                yb = a.draw(c, x + self.xa, top)
                if a.ends_break and c.exit_x is not None:
                    line(c, [(x + self.xa, yb), (x + self.xa, yb - STUB), (c.exit_x, yb - STUB)])
                    c.breaks.append(yb - STUB)
                else:
                    line(c, [(x + self.xa, yb), (x + self.xa, yb - STUB), (x + self.xl, yb - STUB)])
                    merges.append(yb - STUB)
            else:
                if a.ends_break and c.exit_x is not None:
                    line(c, [(x + w / 2, yc), (c.exit_x, yc)])
                    c.breaks.append(yc)
                else:
                    line(c, [(x + w / 2, yc), (x + self.xl, yc)])
                    merges.append(yc)
        ylast = self.rows[-1][0] - self.dh[-1] / 2
        if self.els:
            line(c, [(x, ylast), (x, ylast - GAP)], arrow=not self.els.entry_dot)
            lab(c, x + 0.08, ylast - 0.05, 'No', 'north west')
            yb = self.els.draw(c, x, ylast - GAP)
            line(c, [(x, yb), (x, self.yj)])
        else:
            line(c, [(x, ylast), (x, self.yj)])
            lab(c, x + 0.08, ylast - 0.05, 'No', 'north west')
        if merges:
            top = max(merges)
            line(c, [(x + self.xl, top), (x + self.xl, self.yj), (x, self.yj)], arrow=True)
            for m in merges:
                if m != top:
                    dot(c, x + self.xl, m)
        if merges:
            dot(c, x, self.yj)
        return self.yj

def has_break(items):
    for n in items:
        if n.kind == 'break':
            return True
        if n.kind == 'if':
            if any(has_break(ks) for _, ks in n.alts) or has_break(n.kids):
                return True
    return False

class Loop:   # while (pre-test), dowhile (post-test), forever
    entry_dot = True
    def __init__(self, n):
        self.kind, self.cond = n.kind, n.text
        self.body = Seq(n.kids)
        self.brk = has_break(n.kids)
        self.dw = max(2.6, vis_len(self.cond) * CW * 1.45 + 0.7) if self.kind != 'forever' else 0
        self.L = max(self.dw / 2, self.body.L) + LANE
        self.R = max(self.dw / 2, self.body.R) + LANE
        if self.kind == 'while':
            self.H = GAP + DH + GAP + self.body.H + STUB + 0.4
        elif self.kind == 'dowhile':
            self.H = GAP + self.body.H + GAP + DH + (0.4 if self.brk else 0)
        else:
            self.H = GAP + self.body.H + STUB + 0.4
        self.ends_break = False
    def draw(self, c, x, y):
        xb, xe = x - self.L, x + self.R
        saved = (c.exit_x, c.breaks)
        c.exit_x, c.breaks = xe, []
        dot(c, x, y)
        if self.kind == 'while':
            yc = y - GAP - DH / 2
            line(c, [(x, y), (x, yc + DH / 2)], arrow=True)
            c.w(r'\node[c5d, aspect=%s, minimum width=%scm, minimum height=%scm] at (%s,%s) {%s};' %
                (f(self.dw / DH), f(self.dw), f(DH), f(x), f(yc), tex(self.cond)))
            line(c, [(x, yc - DH / 2), (x, yc - DH / 2 - GAP)], arrow=True)
            lab(c, x + 0.08, yc - DH / 2 - 0.05, 'Yes', 'north west')
            bb = self.body.draw(c, x, yc - DH / 2 - GAP)
            yb = bb - STUB
            line(c, [(x, bb), (x, yb), (xb, yb), (xb, y), (x, y)], arrow=True)
            ye = yb - 0.4
            line(c, [(x + self.dw / 2, yc), (xe, yc), (xe, ye), (x, ye)], arrow=True)
            lab(c, x + self.dw / 2 + 0.05, yc + 0.03, 'No', 'south west')
        elif self.kind == 'dowhile':
            line(c, [(x, y), (x, y - GAP)], arrow=True)
            bb = self.body.draw(c, x, y - GAP)
            yc = bb - GAP - DH / 2
            line(c, [(x, bb), (x, yc + DH / 2)], arrow=True)
            c.w(r'\node[c5d, aspect=%s, minimum width=%scm, minimum height=%scm] at (%s,%s) {%s};' %
                (f(self.dw / DH), f(self.dw), f(DH), f(x), f(yc), tex(self.cond)))
            line(c, [(x - self.dw / 2, yc), (xb, yc), (xb, y), (x, y)], arrow=True)
            lab(c, x - self.dw / 2 - 0.05, yc + 0.03, 'Yes', 'south east')
            lab(c, x + 0.08, yc - DH / 2 - 0.05, 'No', 'north west')
            ye = yc - DH / 2
            if self.brk:
                ye -= 0.4
                line(c, [(x, yc - DH / 2), (x, ye)])
        else:
            line(c, [(x, y), (x, y - GAP)], arrow=True)
            bb = self.body.draw(c, x, y - GAP)
            yb = bb - STUB
            line(c, [(x, bb), (x, yb), (xb, yb), (xb, y), (x, y)], arrow=True)
            ye = yb - 0.4
        if c.breaks:
            top = max(c.breaks)
            if self.kind == 'while':
                for b in c.breaks:
                    dot(c, xe, b)
            else:
                line(c, [(xe, top), (xe, ye), (x, ye)], arrow=True)
                for b in c.breaks:
                    if b != top:
                        dot(c, xe, b)
        if self.kind != 'dowhile' or self.brk:
            dot(c, x, ye)
        c.exit_x, c.breaks = saved
        return ye

def make(n):
    if n.kind == 'if':
        return Ladder(n)
    if n.kind in ('while', 'dowhile', 'forever'):
        return Loop(n)
    return Box(n)

def flowchart(tree, ends=('Start', 'Stop')):
    a, b = ends
    items = [N('start' if a == 'Start' else 'proc', a)] + tree + [N('stop' if b == 'Stop' else 'proc', b)]
    s = Seq(items)
    c = Ctx()
    s.draw(c, 0, 0)
    return '\n'.join(c.out), s.L + s.R, s.H, s.L

# ---------------------------------------------------------------- algorithm
class Lbl:          # a place in the step list that a 'go to' points at
    alias = None
    no = 0
class St:           # one numbered step
    def __init__(self, text=None, cond=None):
        self.text, self.cond, self.go, self.no = text, cond, None, 0
class Go:           # 'go to'; joined to the step before it, or a step of its own
    def __init__(self, target):
        self.target, self.fate, self.no = target, None, 0

def always_jumps(ns):
    # True when the last item never falls through (every branch ends in break/continue)
    if not ns:
        return False
    n = ns[-1]
    if n.kind in ('break', 'continue'):
        return True
    if n.kind == 'if' and n.kids:
        return all(always_jumps(ks) for _, ks in n.alts) and always_jumps(n.kids)
    return False

def algorithm(tree):
    seq, loops = [], []
    def only_jump(ks):
        return len(ks) == 1 and ks[0].kind in ('break', 'continue')
    def items(ns):
        for n in ns:
            if n.kind in ('break', 'continue'):
                seq.append(Go(loops[-1][n.kind]))
            else:
                one(n)
    def one(n):
        if n.kind == 'if':
            end = Lbl()
            for cnd, ks in n.alts:
                st = St(cond=' '.join(dlines(cnd)))
                seq.append(st)
                if only_jump(ks):
                    yes = loops[-1][ks[0].kind]
                elif not ks:
                    yes = end
                else:
                    yes = Lbl()
                    seq.append(yes)
                    items(ks)
                    if ks[-1].kind not in ('break', 'continue'):
                        seq.append(Go(end))
                no = Lbl()
                seq.append(no)
                st.targets = (yes, no)
            if only_jump(n.kids):           # else part is only break/continue: the 'otherwise' jumps there
                st.targets = (st.targets[0], loops[-1][n.kids[0].kind])
            else:
                items(n.kids)
            seq.append(end)
        elif n.kind in ('while', 'forever', 'dowhile'):
            top, ext, cont = Lbl(), Lbl(), Lbl()
            loops.append({'break': ext, 'continue': cont, 'placed': False})
            seq.append(top)
            if n.kind == 'while':
                st = St(cond=n.text)
                seq.append(st)
                yes = Lbl()
                seq.append(yes)
                st.targets = (yes, ext)
            items(n.kids)
            info = loops.pop()
            if n.kind == 'dowhile':
                if not info['placed']:
                    seq.append(cont)
                st = St(cond=n.text)
                st.targets = (top, ext)
                seq.append(st)
            else:
                if not info['placed']:
                    cont.alias = top
                if not always_jumps(n.kids):
                    seq.append(Go(top))
            seq.append(ext)
        else:
            if n.kind == 'next' and loops:
                seq.append(loops[-1]['continue'])
                loops[-1]['placed'] = True
            seq.append(St(alg_text(n)))
    seq.append(St('Start.'))
    items(tree)
    seq.append(St('Stop.'))
    def where(l):
        while l.alias is not None:
            l = l.alias
        return seq.index(l)
    # a 'go to' whose target is only another 'go to' jumps straight to the final place
    def final(l):
        for _ in range(50):
            j = where(l)
            while j < len(seq) and isinstance(seq[j], Lbl):
                j += 1
            if j < len(seq) and isinstance(seq[j], Go):
                l = seq[j].target
            else:
                return l
        return l
    for g in seq:
        if isinstance(g, Go):
            g.target = final(g.target)
        elif isinstance(g, St) and g.cond is not None:
            g.targets = tuple(final(t) for t in g.targets)
    # decide each 'go to': not needed (the target comes next anyway), joined, or its own step
    for p, g in enumerate(seq):
        if not isinstance(g, Go):
            continue
        q = where(g.target)
        if q > p and all(isinstance(x, Lbl) or (isinstance(x, Go) and x.fate == 'skip') for x in seq[p + 1:q]):
            g.fate = 'skip'
        else:
            r = p - 1           # the step before it, past labels and skipped jumps
            while r > 0 and (isinstance(seq[r], Lbl) or (isinstance(seq[r], Go) and seq[r].fate == 'skip')):
                r -= 1
            prev = seq[r]
            if isinstance(prev, St) and prev.cond is None and prev.go is None:
                g.fate = 'join'
                prev.go = g
            else:
                g.fate = 'own'
    k = 0
    for x in seq:
        if isinstance(x, St) or (isinstance(x, Go) and x.fate == 'own'):
            k += 1
            x.no = k
    def num(l):
        for x in seq[where(l):]:
            if x.no and not (isinstance(x, Go) and x.fate != 'own'):
                return x.no
    out = []
    for x in seq:
        if isinstance(x, St):
            if x.cond is not None:
                t = f'If {x.cond}, go to Step {num(x.targets[0])}; otherwise go to Step {num(x.targets[1])}.'
            else:
                t = x.text
            if x.go:
                t += f' Go to Step {num(x.go.target)}.'
            out.append(t)
        elif isinstance(x, Go) and x.fate == 'own':
            out.append(f'Go to Step {num(x.target)}.')
    return out

# ---------------------------------------------------------------- running the program
def run(meta):
    name = meta['name']
    os.makedirs(os.path.join(CDIR, 'build'), exist_ok=True)
    src = os.path.join(CDIR, 'build', name + '.c')
    exe = os.path.join(CDIR, 'build', name + '.exe')
    open(src, 'w', encoding='utf-8').write(meta['code'])
    cmd = [GCC, '-std=gnu99', '-Wall', '-include', os.path.join(CDIR, 'echo.h'), src, '-o', exe, '-lm']
    r = subprocess.run(cmd, capture_output=True, text=True)
    warn = [l for l in r.stderr.split('\n') if 'warning' in l and 'echo.h' not in l and 'gets' not in l]
    if r.returncode:
        raise SystemExit(f'{name}: compile error\n{r.stderr}')
    outs = []
    for lines in (meta['run'] or [meta['input']]):
        lines = [l.strip() for l in lines]
        stdin = '\n'.join(lines) + ('\n' if lines else '')
        p = subprocess.run([exe], input=stdin, capture_output=True, text=True, timeout=10)
        o = p.stdout.replace('\r\n', '\n')
        if not o.endswith('\n'):
            o += '\n'
        outs.append(o)
    return '\n'.join(outs), warn

# ---------------------------------------------------------------- LaTeX
def write(meta, variants):
    os.makedirs(GEN, exist_ok=True)
    name = meta['name']
    tree = parse_flow(meta['flow'])
    alg = [tex(a) for a in meta['alg']] if meta['alg'] else [tex(a) for a in algorithm(tree)]
    tz, W, H, L = flowchart(tree)
    sc = float(meta.get('scale', 1.15))
    sc = min(sc, 15.0 / H)           # never taller than 15 cm: a block taller than the page makes LaTeX loop
    side = meta.get('side', 'auto')
    side = (W * sc <= 8.4) if side == 'auto' else side == 'yes'
    pic = '\\includegraphics[scale=%s, keepaspectratio]{%s}' % (sc, chart(name, tz))
    steps = '\n'.join(r'    \item ' + a for a in alg)
    alg_block = '\\cblocktitle{Algorithm}\n{\\raggedright\\begin{steps}\n' + steps + '\n\\end{steps}\\par}'
    flow_block = '\\cblocktitle{Flowchart}\\par\\smallskip\n{\\centering\\adjustbox{max width=\\linewidth}{' + pic + '}\\par}'
    head = [f'% made by _tools/c5.py from _tools/c/{name}.c: do not edit']
    # the stand-alone algorithm + flowchart (used before C is taught)
    if side:
        af = ('\\par\\noindent\\begin{minipage}[t]{0.46\\linewidth}\\vspace{0pt}\n' + alg_block +
              '\n\\end{minipage}\\hfill\\begin{minipage}[t]{0.52\\linewidth}\\vspace{0pt}\n' + flow_block +
              '\n\\end{minipage}\\par\\medskip')
    else:
        af = ('\\par\\noindent\\begin{minipage}{\\linewidth}\n' + alg_block + '\n\\end{minipage}\\par\\medskip\n' +
              '\\noindent\\begin{minipage}{\\linewidth}\n' + flow_block + '\n\\end{minipage}\\par\\medskip')
    af_h = af.replace('\\par\\noindent\\begin{minipage}', '\\par\\noindent\\begin{minipage}{\\linewidth}\\cprogheader\\par\\noindent\\begin{minipage}', 1).replace('\\end{minipage}\\par\\medskip', '\\end{minipage}\\end{minipage}\\par\\medskip', 1)
    open(os.path.join(GEN, name + '_flow.tex'), 'w', encoding='utf-8').write('\n'.join(head + [af_h]) + '\n')
    # the full program. Compact layout when it fits:
    #   [ algorithm + flowchart | code + output ]      read left column, then right column
    # Each column is a minipage, so the block never splits; two blocks fit on one page.
    # \cprogheader is the question box given by \cprogx; it is glued to the block.
    TEXTW = 18.0
    CH = 0.185                      # width of one \small typewriter character at 11pt (0.525em), cm
    maxlen = max(len(l.expandtabs(4)) for l in meta['code'].split('\n'))
    outtxt = meta['_run'][0].replace('@[', '').replace(']@', '')
    outlen = max(len(l) for l in outtxt.split('\n'))
    code_w = max(maxlen * CH + 1.2, outlen * CH + 0.9)   # code needs line numbers + frame; console its padding
    flow_w = W * sc + 0.3
    o = list(head)
    lab0 = '~(' + tex(meta['variant']) + ')' if meta.get('variant') else ''
    left = TEXTW - code_w - 0.5
    if 'scale' not in meta:             # beside the code a chart is drawn at its natural size (or smaller)
        sc1 = min(1.0, 15.0 / H)
        flow_block = flow_block.replace('scale=%s,' % sc, 'scale=%.2f,' % sc1)
        sc = sc1
        flow_w = W * sc + 0.3
    if flow_w > left and 'scale' not in meta and (left - 0.3) / W >= 0.9:
        sc2 = (left - 0.3) / W          # a little smaller, so it fits beside the code
        flow_w = W * sc2 + 0.3
        flow_block = flow_block.replace('scale=%s,' % sc, 'scale=%.2f,' % (sc2 - 0.005))
    # rough heights (cm) of the two columns; the whole block must stay well under a page (about 25 cm)
    n_out = outtxt.count('\n') + 1
    h_left = 1.2 + 0.6 * len(alg) + 1.0 + H * sc
    h_right = 1.0 + 0.47 * meta['code'].count('\n') + 1.6 + 0.47 * n_out
    tall = max(h_left, h_right) > 19.0
    code_only = maxlen * CH + 1.2
    aw = TEXTW - code_only - flow_w - 0.8       # room for the algorithm in a three-column layout
    if H * sc > 7.0 and aw >= 4.0 and not tall:
        # a tall, narrow chart (a loop): [ algorithm | flowchart | code + output ], about half the height
        blk = ('\\par\\noindent\\begin{minipage}{\\linewidth}\\cprogheader\n'
               '\\noindent\\begin{minipage}[t]{%.3f\\linewidth}\\vspace{0pt}\n' % (aw / TEXTW) + alg_block +
               '\n\\end{minipage}\\hfill\\begin{minipage}[t]{%.3f\\linewidth}\\vspace{0pt}\n' % (flow_w / TEXTW) + flow_block +
               '\n\\end{minipage}\\hfill\\begin{minipage}[t]{%.3f\\linewidth}\\vspace{0pt}\n' % (code_only / TEXTW) +
               '\\cprogsrc{%s}{%s}' % (name, lab0) +
               ('\n\\medskip\n\\cprogout{%s}' % name if outlen * CH + 0.9 <= code_only else '') +
               '\n\\end{minipage}' +
               ('' if outlen * CH + 0.9 <= code_only else '\\par\\medskip\\noindent\\cprogout{%s}' % name) +
               '\\end{minipage}\\par\\medskip')
        o.append(blk)
        rest = variants
    elif flow_w <= left and left >= 6.0 and not tall:
        blk = ('\\par\\noindent\\begin{minipage}{\\linewidth}\\cprogheader\n'
               '\\noindent\\begin{minipage}[t]{%.3f\\linewidth}\\vspace{0pt}\n' % (left / TEXTW) + alg_block +
               '\n\\medskip\n' + flow_block +
               '\n\\end{minipage}\\hfill\\begin{minipage}[t]{%.3f\\linewidth}\\vspace{0pt}\n' % (code_w / TEXTW) +
               '\\cprogsrc{%s}{%s}\n\\medskip\n\\cprogout{%s}' % (name, lab0, name) +
               '\n\\end{minipage}\\end{minipage}\\par\\medskip')
        o.append(blk)
        rest = variants
    else:
        # Row A: question + [ algorithm | flowchart ]; the chart may shrink to 0.7 to fit beside the steps
        sc3 = min(1.0, 15.0 / H, 10.5 / W) if 'scale' not in meta else sc
        fw = W * sc3 + 0.3
        lw = TEXTW - fw - 0.4
        fb = flow_block.replace('scale=%s,' % sc, 'scale=%.2f,' % sc3) if 'scale' not in meta else flow_block
        if lw >= 6.0 and sc3 >= 0.7:
            o.append('\\par\\noindent\\begin{minipage}{\\linewidth}\\cprogheader\n'
                     '\\noindent\\begin{minipage}[t]{%.3f\\linewidth}\\vspace{0pt}\n' % (lw / TEXTW) + alg_block +
                     '\n\\end{minipage}\\hfill\\begin{minipage}[t]{%.3f\\linewidth}\\vspace{0pt}\n' % (fw / TEXTW) + fb +
                     '\n\\end{minipage}\\end{minipage}\\par\\medskip')
        else:
            o.append(af_h)
        rest = [meta] + variants
    for v in [meta] + variants:
        out, _ = v['_run']
        os.makedirs(os.path.join(GEN, 'src'), exist_ok=True)
        open(os.path.join(GEN, 'src', v['name'] + '.c'), 'w', encoding='utf-8').write(v['code'])
        open(os.path.join(GEN, 'src', v['name'] + '.txt'), 'w', encoding='utf-8').write(out)
    # Row B for each code: [ code | output ] side by side when both fit, else the output under the code
    for v in rest:
        lab_ = '~(' + tex(v['variant']) + ')' if v.get('variant') else ''
        ml = max(len(l.expandtabs(4)) for l in v['code'].split('\n'))
        ot = v['_run'][0].replace('@[', '').replace(']@', '')
        cw = ml * CH + 1.2
        ow = max(len(l) for l in ot.split('\n')) * CH + 0.9
        if v['code'].count('\n') > 24:
            # a long listing may run on to the next page, so no half-empty page is left; the output stays whole
            o.append('\\par\\Needspace{6\\baselineskip}\\cprogsrc{%s}{%s}\n'
                     '\\par\\noindent\\begin{minipage}{\\linewidth}\\cprogout{%s}\\end{minipage}\\par\\medskip' % (v['name'], lab_, v['name']))
        elif cw + ow + 0.4 <= TEXTW:
            ow = TEXTW - cw - 0.4
            o.append('\\par\\noindent\\begin{minipage}{\\linewidth}\n'
                     '\\noindent\\begin{minipage}[t]{%.3f\\linewidth}\\vspace{0pt}\n\\cprogsrc{%s}{%s}\n' % (cw / TEXTW, v['name'], lab_) +
                     '\\end{minipage}\\hfill\\begin{minipage}[t]{%.3f\\linewidth}\\vspace{0pt}\n\\cprogout{%s}\n' % (ow / TEXTW, v['name']) +
                     '\\end{minipage}\\end{minipage}\\par\\medskip')
        else:
            o.append('\\cprogcode{%s}{%s}' % (v['name'], lab_))
    open(os.path.join(GEN, name + '.tex'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
    return alg, W, H

# ---------------------------------------------------------------- syntax charts
# The general flowchart of each statement, drawn beside its syntax box (\\begin{csyntax}).
SYNTAX = {
    'if': '''if condition
  proc statement(s)''',
    'ifelse': '''if condition
  proc statement 1
else
  proc statement 2''',
    'nested': '''if condition 1
  if condition 2
    proc action 1
  else
    proc action 2
else
  if condition 3
    proc action 3
  else
    proc action 4''',
    'ladder': '''if condition 1
  proc action 1
elif condition 2
  proc action 2
else
  proc default action''',
    'loop': '''set initial value
while condition
  proc statement(s)
  next update''',
    'dowhile': '''set initial value
do
  proc statement(s)
  next update
while condition''',
    'continue': '''while condition
  proc statement(s)
  if continue condition
    continue
  proc rest of the body''',
    'break': '''while condition
  proc statement(s)
  if break condition
    break
  proc rest of the body''',
    'switch': '''if value matches case 1
  proc block 1; break
elif value matches case 2
  proc block 2; break
else
  proc default block''',
}

def syntax_charts():
    for k, flow in SYNTAX.items():
        tz, W, H, L = flowchart(parse_flow(flow.split('\n')), ends=('statement before', 'next statement'))
        open(os.path.join(GEN, 'syn_' + k + '.tex'), 'w', encoding='utf-8').write(
            '%% made by _tools/c5.py (SYNTAX): do not edit\n\\includegraphics[scale=0.95]{%s}\n' % chart('syn_' + k, tz))
        print(f'syntax chart {k}: {W:.1f} x {H:.1f} cm')

def main(names):
    syntax_charts()
    files = sorted(x for x in os.listdir(CDIR) if x.endswith('.c'))
    progs = {m['name']: m for m in (read_prog(os.path.join(CDIR, x)) for x in files)}
    want = set(names) if names else set(progs)
    bad = 0
    for m in progs.values():
        if m['name'] in want or m.get('share') in want:
            out, warn = run(m)
            m['_run'] = (out, warn)
            if warn:
                print(f'[{m["name"]}] gcc warnings:\n  ' + '\n  '.join(warn))
                bad += 1
    for m in progs.values():
        if m.get('share') or m['name'] not in want and not any(v.get('share') == m['name'] and v['name'] in want for v in progs.values()):
            continue
        if '_run' not in m:
            m['_run'] = run(m)
        vs = [v for v in progs.values() if v.get('share') == m['name']]
        for v in vs:
            if '_run' not in v:
                v['_run'] = run(v)
        alg, W, H = write(m, vs)
        print(f'== {m["name"]}: {m.get("title","")}  [flowchart {W:.1f} x {H:.1f} cm]')
        for i, a in enumerate(alg, 1):
            print(f'   {i}. {a}')
        for v in [m] + vs:
            print('   --- output' + (f' ({v.get("variant")})' if v.get('variant') else ''))
            print('   ' + v['_run'][0].replace('@[', '').replace(']@', '').rstrip().replace('\n', '\n   '))
    compile_charts()
    return bad

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
