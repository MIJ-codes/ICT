# Chapter 6 (Database): every SQL example is run in real SQLite, and its code and REAL result go to the chapter.
#   python _tools/sql6.py [names]          (no names: all files in _tools/sql/)
#
# _tools/sql/school.sql  the running example (school.db): Student and Result. Every example starts from it, fresh.
# _tools/sql/q_NAME.sql  one command for \sqlex{q_NAME}{title}{question}. Directive lines (not shown):
#     -- @show: Table      the command changes this table: Before and After grids instead of a Result grid
#     -- @setup: file      start from _tools/sql/db_file.sql (another database) instead of school.sql
#     -- @structure: Table the command changes the table's columns: Before and After structure grids
#                          (column with its PK/FK tag, type, NOT NULL, UNIQUE, References); a new table: its structure only
#     -- @tables           the command adds, renames or drops a table: the list of tables, Before and After
#     -- @error            the command must fail: the box shows SQLite's real error message
#     -- @label: word      the header of the result part (default Result)
#     -- @indexes: yes     the command makes or drops an index: the list of indexes, Before and After
#     -- @pre: SQL         run before the command, not shown (several lines allowed)
# _tools/sql/b_NAME.sql  one statement grown step by step, \sqlsteps{b_NAME}{title}{question}: each step is
#     -- @step: one line on what it changes, then the whole statement; [[ ... ]] marks the new part (one line).
#
# Writes to Figures/ch6/gen/:
#   NAME.sql (the code as run), NAME_code.tex (\sqlL lines, coloured like the sqlide listing style),
#   NAME.tex (\sqlbox{select|change}{NAME}{note}{longest line}{table}),
#   NAME_res.tex, or NAME_before.tex + NAME_after.tex (\dbgrid tables),
#   b_NAME.tex (\sqlstepdo lines; every step has its own b_NAME_sN_code.tex and _res.tex),
#   tab_DB_TABLE.tex (every table of school.db and of every db_DB.sql as it starts, for \dbtable[DB]{TABLE}),
#   rel_DB_PARENT_CHILD.tex (both tables side by side, the child rows in parent order, each parent row and its
#   child rows in one colour, joined by one line and a bracket).
import sqlite3, re, os, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sql')
OUT = os.path.join(HERE, '..', 'Figures', 'ch6', 'gen')
os.makedirs(OUT, exist_ok=True)

# the same words as the sqlide listing style (style/ictsql.tex)
KW = set('''SELECT FROM WHERE AND OR NOT IN LIKE BETWEEN IS NULL ORDER BY ASC DESC GROUP HAVING AS DISTINCT
INSERT INTO VALUES UPDATE SET DELETE CREATE TABLE DROP ALTER ADD COLUMN RENAME TO PRIMARY KEY FOREIGN REFERENCES
UNIQUE CHECK DEFAULT INDEX ON JOIN INNER LEFT TRUNCATE DATABASE USE GRANT REVOKE COMMIT ROLLBACK SAVEPOINT BEGIN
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
        if m and m.group(1) == 'pre':      # several @pre lines: run in order, not shown
            meta['pre'] = meta.get('pre', '') + m.group(2).strip() + '\n'
        elif m and m.group(1) != 'step':
            meta[m.group(1)] = m.group(2).strip()
        else:
            code.append(line)
    return meta, '\n'.join(code).strip('\n')


def fresh(meta):
    con = sqlite3.connect(':memory:')
    con.execute('PRAGMA foreign_keys = ON')   # as in DB Browser for SQLite: a foreign key is checked
    db = meta.get('setup', 'school')
    _, setup = read(db if db == 'school' else 'db_' + db)
    con.executescript(setup)
    con.executescript(meta.get('pre', ''))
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


class Raw(str):
    """A cell already written in LaTeX (a PK / FK tag in a structure grid): not escaped."""


def show(v):
    return r'\dbnull' if v is None else v if isinstance(v, Raw) else tex(v)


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


def structure(con, t):
    """The table's columns as DB Browser's Edit Table dialog shows them: one row per column."""
    info = con.execute(f'PRAGMA table_info("{t}")').fetchall()
    if not info:
        return None
    fk = {r[3]: f'{r[2]}({r[4]})' for r in con.execute(f'PRAGMA foreign_key_list("{t}")')}
    uq = set()
    for idx in con.execute(f'PRAGMA index_list("{t}")'):
        if idx[2] and idx[3] == 'u':
            cs = [r[2] for r in con.execute(f'PRAGMA index_info("{idx[1]}")')]
            if len(cs) == 1:
                uq.add(cs[0])
    rows = []
    for cid, name, typ, nn, dflt, pk in info:
        # the column name carries the same PK / FK tags as the header of a data grid
        cell = Raw((r'\dbpk{}' if pk else '') + (r'\dbfk{}' if name in fk else '') + tex(name))
        rows.append((cell, typ or '', 'yes' if nn else '', 'yes' if name in uq else '',
                     fk.get(name, ''), '' if dflt is None else str(dflt)))
    return rows

SCOLS = ['Column', 'Type', 'NOT NULL', 'UNIQUE', 'References', 'DEFAULT']


def trim(cols, rowsets):
    """Leave out the structure columns that are empty in every grid shown."""
    keep = [j for j in range(len(cols)) if j < 2 or any(r[j] for rows in rowsets for r in rows)]
    return [cols[j] for j in keep], [[tuple(r[j] for j in keep) for r in rows] for rows in rowsets]


def diff(before, after, key=0):
    """States and changed cells of two row lists matched on column key (structure, table lists)."""
    bk = {r[key]: r for r in before}; ak = {r[key]: r for r in after}
    bst, ast, bch, ach = [], [], {}, {}
    for i, r in enumerate(before):
        if r[key] not in ak: bst.append('del')
        elif ak[r[key]] != r: bst.append('upd'); bch[i] = {j for j in range(len(r)) if ak[r[key]][j] != r[j]}
        else: bst.append('')
    for i, r in enumerate(after):
        if r[key] not in bk: ast.append('new')
        elif bk[r[key]] != r: ast.append('upd'); ach[i] = {j for j in range(len(r)) if bk[r[key]][j] != r[j]}
        else: ast.append('')
    return bst, ast, bch, ach


def indexlist(con):
    return [(i, t, ', '.join(r[2] for r in con.execute(f'PRAGMA index_info("{i}")')))
            for i, t in con.execute("SELECT name, tbl_name FROM sqlite_master WHERE type = 'index' AND sql IS NOT NULL")]


def tablelist(con):
    return [(t, con.execute(f'SELECT count(*) FROM "{t}"').fetchone()[0])
            for (t,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY rowid")]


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
    db = meta.get('db', meta.get('setup', 'school') + '.db')   # @db: name shown (a new database)
    label = meta.get('label', 'Result')
    pre = f'\\def\\sqldb{{{tex(db)}}}\\def\\sqlreslabel{{{label}}}'
    if 'error' in meta:
        try:
            run(con, code)
        except sqlite3.Error as e:
            msg = 'Error: ' + str(e)
        else:
            raise SystemExit(name + ': expected an error, the command ran')
        write(name + '_msg.tex', tex(msg) + '\n')
        write(name + '.tex', pre + f'\\sqlbox{{error}}{{{name}}}{{the command fails}}{{{width(code)}}}{{}}\n')
        print(name, '->', msg)
        return
    if 'structure' in meta or 'tables' in meta or 'indexes' in meta:
        t = meta.get('structure')
        if t:
            get, cols = (lambda: structure(con, t)), SCOLS
        elif 'tables' in meta:
            get, cols = (lambda: tablelist(con)), ['Table', 'Rows']
        else:
            get, cols = (lambda: indexlist(con)), ['Index', 'Table', 'Column']
        before = get()
        run(con, code)
        after = get()
        if after is None:          # ALTER TABLE ... RENAME: follow the new name
            m = re.search(r'RENAME\s+TO\s+"?(\w+)', code, re.I); t = m.group(1); after = structure(con, t)
        if before is None:         # a new table: its structure only
            if t: cols, (after,) = trim(cols, [after])
            write(name + '_res.tex', grid(cols, after))
            write(name + '.tex', pre.replace(label + '}', (label if 'label' in meta else 'Structure') + '}')
                  + f'\\sqlbox{{select}}{{{name}}}{{table {tex(t)}}}{{{width(code)}}}{{}}\n')
            print(name, '-> new table', t, after)
            return
        if t: cols, (before, after) = trim(cols, [before, after])
        bst, ast, bch, ach = diff(before, after)
        write(name + '_before.tex', grid(cols, before, states=bst, changed=bch))
        write(name + '_after.tex', grid(cols, after, states=ast, changed=ach))
        note = ('structure of ' + tex(t)) if t else ('tables of ' if 'tables' in meta else 'indexes of ') + tex(db)
        write(name + '.tex', pre + f'\\sqlbox{{change}}{{{name}}}{{{note}}}{{{width(code)}}}{{{note}}}\n')
        print(name, '->', note, before, '=>', after)
        return
    if 'show' in meta and not con.execute('SELECT 1 FROM sqlite_master WHERE name = ?', (meta['show'],)).fetchone():
        t = meta['show']           # the command makes this table (CREATE TABLE ... AS SELECT): show the new table
        run(con, code)
        cur = con.execute(f'SELECT * FROM "{t}"')
        cols, rows = [d[0] for d in cur.description], cur.fetchall()
        write(name + '_res.tex', grid(cols, rows))
        lab = meta.get('label', 'New table')
        write(name + '.tex', pre.replace('{' + label + '}', '{' + tex(lab) + '}')
              + f'\\sqlbox{{select}}{{{name}}}{{{tex(t)}: {rows_word(len(rows))}}}{{{width(code)}}}{{}}\n')
        print(name, '-> new table', t, cols, rows)
        return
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
        write(name + '.tex', pre + f'\\sqlbox{{change}}{{{name}}}{{{note}}}{{{width(code)}}}{{{tex(t)}}}\n')
        print(name, '->', note, ast)
    else:
        cols, rows = run(con, code)
        write(name + '_res.tex', grid(cols, rows))
        note = rows_word(len(rows))
        write(name + '.tex', pre + f'\\sqlbox{{select}}{{{name}}}{{{note}}}{{{width(code)}}}{{}}\n')
        print(name, '->', note, cols)
        for r in rows:
            print('   ', r)


def build(name):
    text = open(os.path.join(SRC, name + '.sql'), encoding='utf-8').read()
    parts = re.split(r'^--\s*@step:\s*(.*)$', text, flags=re.M)
    meta = dict(re.findall(r'^--\s*@(\w+):\s*(.*)$', parts[0], flags=re.M))
    steps = parts[1:]
    out = [f'\\def\\sqldb{{{tex(meta.get("setup", "school"))}.db}}\\def\\sqlreslabel{{Result}}%']
    for k in range(0, len(steps), 2):
        note, code = steps[k].strip(), steps[k + 1].strip('\n')
        stem = f'{name}_s{k // 2 + 1}'
        cols, rows = run(fresh(meta), code.replace('[[', '').replace(']]', ''))
        write(stem + '_code.tex', code_tex(code))
        write(stem + '_res.tex', grid(cols, rows))
        out.append(f'\\sqlstepdo{{{k // 2 + 1}}}{{{tex(note)}}}{{{stem}}}{{{rows_word(len(rows))}}}{{{width(code)}}}')
        print(name, k // 2 + 1, rows_word(len(rows)), rows)
    write(name + '.tex', '\n'.join(out) + '\n')


def tables(db='school'):
    con = fresh({'setup': db})
    names = [t for (t,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table'")]
    for t in names:
        pk, fk = keys(con, t)
        cur = con.execute(f'SELECT * FROM "{t}"')
        cols = [d[0] for d in cur.description]
        write(f'tab_{db}_{t}.tex', grid(cols, cur.fetchall(), pk, fk))
        print(db, 'table', t, 'pk', sorted(pk), 'fk', fk)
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
            one = pk == {col}      # the foreign key is the whole primary key of the child: 1 : 1
            write(f'rel_{db}_{parent}_{child}.tex', ('{\\def\\dbrelkind{one}' if one else '{') +
                  f'\\dbrelfig{{{tex(parent)}}}{{{tex(child)}}}{{%\n' + grid(pcols, prows, ppk, pfk, pst) + '}{%\n'
                  + grid(ccols, crows, pk, fk, cst) + '}{' + links + '}}\n')
            print('relation', parent, '->', child, colour_of)


if __name__ == '__main__':
    print('SQLite', sqlite3.sqlite_version)
    names = sys.argv[1:] or sorted(os.path.splitext(os.path.basename(f))[0] for f in glob.glob(SRC + '/*.sql'))
    for db in ['school'] + sorted(os.path.basename(f)[3:-4] for f in glob.glob(SRC + '/db_*.sql')):
        tables(db)
    for n in names:
        if n == 'school' or n.startswith('db_'):
            continue
        (build if n.startswith('b_') else query)(n)
