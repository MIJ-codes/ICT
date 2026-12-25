# Tidies end-of-line comments so the code stays narrow enough to sit beside its flowchart:
#   1. consecutive lines with end comments are aligned two spaces after the longest code part of that group;
#   2. a line still longer than LIMIT gets its comment moved onto its own line above the code.
# hello.c and sum2.c keep their wide, hand-aligned teaching comments.
# Usage: python _tools/c5_fixcomments.py [file.c ...]
import re, sys, os, glob
LIMIT = int(os.environ.get("C5_LIMIT", "54"))   # C5_LIMIT=42 for programs shown in three columns
KEEP = ('hello.c', 'sum2.c')
RX = re.compile(r'^(\s*)(.*?\S)\s+(//.*)$')
files = sys.argv[1:] or glob.glob(os.path.join(os.path.dirname(__file__), 'c', '*.c'))
for f in files:
    if os.path.basename(f) in KEEP:
        continue
    src = open(f, encoding='utf-8').read()
    head_end = src.index('@*/') + 3
    head, body = src[:head_end], src[head_end:]
    lines = body.split('\n')
    def ec(l):          # (indent, code, comment) for a line with an end comment, else None
        m = RX.match(l)
        return m.groups() if m and '"' not in m.group(3) else None
    out, i = [], 0
    while i < len(lines):
        if not ec(lines[i]):
            out.append(lines[i]); i += 1; continue
        j = i
        while j < len(lines) and ec(lines[j]):
            j += 1
        grp = [ec(l) for l in lines[i:j]]
        col = max(len(a + b) for a, b, _ in grp) + 2
        for a, b, c in grp:
            if col + len(c) > LIMIT and len(a + b) + 2 + len(c) > LIMIT:
                out.append(a + c); out.append(a + b)
            else:
                out.append((a + b).ljust(min(col, LIMIT - len(c))) + c)
        i = j
    new = head + '\n'.join(out)
    if new != src:
        open(f, 'w', encoding='utf-8').write(new)
        print('changed', os.path.basename(f))
