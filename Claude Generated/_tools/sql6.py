# Chapter 6 (Database): every SQL example is run in real SQLite, and its code and REAL result go to the chapter.
#   python _tools/sql6.py [names]          (no names: all files in _tools/sql/)
#
# _tools/sql/school.sql  the running example (school.db): Student and Result. Every example starts from it, fresh.
# _tools/sql/q_NAME.sql  one command for \sqlex{q_NAME}{title}{question}. Directive lines (not shown):
#     -- @show: Table      the command changes this table: Before and After grids instead of a Result grid
#     -- @setup: file      start from _tools/sql/file.sql instead of school.sql
# _tools/sql/b_NAME.sql  one statement grown step by step, \sqlsteps{b_NAME}{title}{question}: each step is
#     -- @step: one line on what it changes, then the whole statement; [[ ... ]] marks the new part (one line).
#
# Writes to Figures/ch6/gen/:
#   NAME.sql (the code as run), NAME_code.tex (\sqlL lines, coloured like the sqlide listing style),
#   NAME.tex (\sqlbox{select|change}{NAME}{note}{longest line}{table}),
#   NAME_res.tex, or NAME_before.tex + NAME_after.tex (\dbgrid tables),
#   b_NAME.tex (\sqlstepdo lines; every step has its own b_NAME_sN_code.tex and _res.tex),
#   tab_TABLE.tex (every table of school.db as it starts, for \dbtable),
#   rel_PARENT_CHILD.tex (both tables side by side, the child rows in parent order, each parent row and its
#   child rows in one colour, joined by one line and a bracket).
import sqlite3, re, os, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sql')
OUT = os.path.join(HERE, '..', 'Figures', 'ch6', 'gen')
os.makedirs(OUT, exist_ok=True)

# the same words as the sqlide listing style (style/ictsql.tex)
KW = set('''SELECT FROM WHERE AND OR NOT IN LIKE BETWEEN IS NULL ORDER BY ASC DESC GROUP HAVING AS DISTINCT
INSERT INTO VALUES UPDATE SET DELETE CREATE TABLE DROP ALTER ADD COLUMN RENAME TO PRIMARY KEY FOREIGN REFERENCES
UNIQUE CHECK DEFAULT INDEX ON JOIN INNER LEFT TRUNCATE DATABASE USE GRANT REVOKE COMMIT ROLLBACK SAVEPOINT
LIMIT'''.split())
TYPES = set('INTEGER TEXT REAL BLOB NUMERIC'.split())
FUNCS = set('SUM AVG COUNT MAX MIN UPPER LOWER LENGTH ROUND'.split())
LINKS = ['c1', 'c2', 'c3', 'c4', 'c5', 'c6']   # row colours of a relation figure (style/ictsql.tex)


def tex(s):
    """Escape a value for LaTeX."""
    rep = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_',
           '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}', "'": r'\textquotesingle{}'}
    return ''.join(rep.get(c, c) for c in str(s))


def read(name):
    text = open(os.path.join(SRC, name + '.sql'), encoding='utf-8').read()
    meta, code = {}, []
    for line in text.splitlines():
        m = re.match(r'--\s*@(\w+):\s*(.*)$', line)
        if m and m.group(1) != 'step':
            meta[m.group(1)] = m.group(2).strip()
        else:
            code.append(line)
    return meta, '\n'.join(code).strip('\n')


def fresh(meta):
    con = sqlite3.connect(':memory:')
    _, setup = read(meta.get('setup', 'school'))
    con.executescript(setup)
    return con


def run(con, code):
    """Run every statement; return (column names, rows) of the last one that gives rows."""
    cols, rows, buf = None, None, ''
    for line in code.splitlines(keepends=True):
        buf += line
        if sqlite3.complete_statement(buf):
            cur = con.execute(buf)
            if cur.description:
                cols, rows = [d[0] for d in cur.description], cur.fetchall()
            buf = ''
    if buf.strip():
        raise SystemExit('incomplete statement: ' + buf)
    return cols, rows


def keys(con, table):
    pk = {r[1] for r in con.execute(f'PRAGMA table_info({table})') if r[5]}
    fk = {r[3]: (r[2], r[4]) for r in con.execute(f'PRAGMA foreign_key_list({table})')}
    return pk, fk


def isnum(v):
    return v is None or isinstance(v, (int, float))


def show(v):
    return r'\dbnull' if v is None else tex(v)


def grid(cols, rows, pk=(), fk=(), states=None, changed=None):
    """A \\dbgrid: one group per row, one group per cell, so TeX can measure the columns and break between rows.
    states[i] in '', new, upd, del, c1..c6; changed[i] = set of column indexes changed (bold)."""
    al = ''.join('r' if rows and all(isnum(r[j]) for r in rows) else 'l' for j in range(len(cols)))
    head = ''.join('{' + (r'\dbpk{}' if c in pk else '') + (r'\dbfk{}' if c in fk else '') + tex(c) + '}' for c in cols)
    out = [r'\dbgrid{' + al + '}{' + str(len(rows)) + '}{%', r'\dbH{' + head + '}%']
    for i, r in enumerate(rows):
        st = states[i] if states else ''
        cells = ''
        for j, v in enumerate(r):
            s = show(v)
            if changed and j in changed.get(i, ()):
                s = r'\dbchg{' + s + '}'
            cells += '{' + s + '}'
        out.append(r'\dbR{' + str(i + 1) + '}{' + st + '}{' + cells + '}%')
    out.append('}')
    return '\n'.join(out) + '\n'


def rows_word(n):
    return f'{n} row' + ('' if n == 1 else 's')


def write(name, text):
    open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n').write(text)


TOKEN = re.compile(r"('(?:[^']|'')*')|(\[\[|\]\])|(--.*$)|([A-Za-z_][A-Za-z_0-9.]*)|(\s+)|(.)")


def colour(line):
    """One line of SQL as LaTeX, coloured like the sqlide listing style; [[...]] is the new part."""
    out = []
    for s, mark, com, word, sp, ch in TOKEN.findall(line):
        if s:
            out.append(r'\sqlstr{' + tex(s).replace(' ', r'\ ') + '}')
        elif mark:
            out.append(r'\sqlnew{' if mark == '[[' else '}')
        elif com:
            out.append(r'\sqlcom{' + tex(com).replace(' ', r'\ ') + '}')
        elif word:
            u = word.upper()
            out.append((r'\sqlkw{' if u in KW else r'\sqlty{' if u in TYPES else r'\sqlfn{' if u in FUNCS else '{')
                       + tex(word) + '}')
        elif sp:
            out.append(r'\ ' * len(sp))
        else:
            out.append(tex(ch))
    return ''.join(out)


def code_tex(code):
    return ''.join(r'\sqlL{' + str(i + 1) + '}{' + colour(l) + '}%\n' for i, l in enumerate(code.splitlines()))


def width(code):
    return max(len(l) for l in code.replace('[[', '').replace(']]', '').splitlines())


def query(name):
    meta, code = read(name)
    write(name + '.sql', code + '\n')
    write(name + '_code.tex', code_tex(code))
    con = fresh(meta)
    if 'show' in meta:
        t = meta['show']
        pk, fk = keys(con, t)
        cols = [r[1] for r in con.execute(f'PRAGMA table_info({t})')]
        before = {r[0]: r[1:] for r in con.execute(f'SELECT rowid, * FROM {t} ORDER BY rowid')}
        run(con, code)
        n = con.execute('SELECT changes()').fetchone()[0]
        after = {r[0]: r[1:] for r in con.execute(f'SELECT rowid, * FROM {t} ORDER BY rowid')}
        bst, ast, bch, ach = [], [], {}, {}
        for i, (k, r) in enumerate(before.items()):
            if k not in after:
                bst.append('del')
            elif after[k] != r:
                bst.append('upd'); bch[i] = {j for j in range(len(r)) if after[k][j] != r[j]}
            else:
                bst.append('')
        for i, (k, r) in enumerate(after.items()):
            if k not in before:
                ast.append('new')
            elif before[k] != r:
                ast.append('upd'); ach[i] = {j for j in range(len(r)) if before[k][j] != r[j]}
            else:
                ast.append('')
        write(name + '_before.tex', grid(cols, list(before.values()), pk, fk, bst, bch))
        write(name + '_after.tex', grid(cols, list(after.values()), pk, fk, ast, ach))
        verb = {'INSERT': 'added', 'UPDATE': 'changed', 'DELETE': 'deleted'}.get(code.split()[0].upper(), 'changed')
        note = rows_word(n) + ' ' + verb
        write(name + '.tex', f'\\sqlbox{{change}}{{{name}}}{{{note}}}{{{width(code)}}}{{{t}}}\n')
        print(name, '->', note, ast)
    else:
        cols, rows = run(con, code)
        write(name + '_res.tex', grid(cols, rows))
        note = rows_word(len(rows))
        write(name + '.tex', f'\\sqlbox{{select}}{{{name}}}{{{note}}}{{{width(code)}}}{{}}\n')
        print(name, '->', note, cols)
        for r in rows:
            print('   ', r)


def build(name):
    text = open(os.path.join(SRC, name + '.sql'), encoding='utf-8').read()
    steps = re.split(r'^--\s*@step:\s*(.*)$', text, flags=re.M)[1:]
    out = []
    for k in range(0, len(steps), 2):
        note, code = steps[k].strip(), steps[k + 1].strip('\n')
        stem = f'{name}_s{k // 2 + 1}'
        cols, rows = run(fresh({}), code.replace('[[', '').replace(']]', ''))
        write(stem + '_code.tex', code_tex(code))
        write(stem + '_res.tex', grid(cols, rows))
        out.append(f'\\sqlstepdo{{{k // 2 + 1}}}{{{tex(note)}}}{{{stem}}}{{{rows_word(len(rows))}}}{{{width(code)}}}')
        print(name, k // 2 + 1, rows_word(len(rows)), rows)
    write(name + '.tex', '\n'.join(out) + '\n')


def tables():
    con = fresh({})
    names = [t for (t,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table'")]
    for t in names:
        pk, fk = keys(con, t)
        cur = con.execute(f'SELECT * FROM {t}')
        cols = [d[0] for d in cur.description]
        write(f'tab_{t}.tex', grid(cols, cur.fetchall(), pk, fk))
        print('table', t, 'pk', sorted(pk), 'fk', fk)
    # every foreign key: the parent and child tables side by side, one colour for each parent row that has children
    for child in names:
        pk, fk = keys(con, child)
        for col, (parent, pcol) in fk.items():
            ppk, pfk = keys(con, parent)
            pcur = con.execute(f'SELECT * FROM {parent}'); pcols = [d[0] for d in pcur.description]; prows = pcur.fetchall()
            ccur = con.execute(f'SELECT * FROM {child}'); ccols = [d[0] for d in ccur.description]; crows = ccur.fetchall()
            pi, ci = pcols.index(pcol), ccols.index(col)
            colour_of, pst = {}, []
            for r in prows:
                if any(c[ci] == r[pi] for c in crows):
                    colour_of[r[pi]] = LINKS[len(colour_of) % len(LINKS)]
                pst.append(colour_of.get(r[pi], ''))
            # the child rows in the order of their parent rows (stable): each parent's rows stand together, so
            # one bracket covers them and no two lines cross
            pos = {r[pi]: k for k, r in enumerate(prows)}
            crows = sorted(crows, key=lambda c: pos.get(c[ci], len(prows)))
            cst = [colour_of.get(c[ci], '') for c in crows]
            links = ''
            for k, r in enumerate(prows):
                js = [j for j, c in enumerate(crows) if c[ci] == r[pi]]
                if js:
                    links += f'\\dbgroup{{{k + 1}}}{{{js[0] + 1}}}{{{js[-1] + 1}}}{{{colour_of[r[pi]]}}}'
            write(f'rel_{parent}_{child}.tex',
                  f'\\dbrelfig{{{parent}}}{{{child}}}{{%\n' + grid(pcols, prows, ppk, pfk, pst) + '}{%\n'
                  + grid(ccols, crows, pk, fk, cst) + '}{' + links + '}\n')
            print('relation', parent, '->', child, colour_of)


if __name__ == '__main__':
    print('SQLite', sqlite3.sqlite_version)
    names = sys.argv[1:] or sorted(os.path.splitext(os.path.basename(f))[0] for f in glob.glob(SRC + '/*.sql'))
    tables()
    for n in names:
        if n == 'school':
            continue
        (build if n.startswith('b_') else query)(n)
