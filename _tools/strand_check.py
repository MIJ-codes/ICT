# A heading left alone at the foot of a page: the last line above the footer is set in a heading size.
# Also a part's header strip ("C code", "HTML code", "SQL" ... with its file name) as the last line of a page:
# its code went on to the next page (alphabet.c, 2026-12-25).
#   python _tools/strand_check.py X.pdf      (table-of-contents pages are skipped: their entries look like headings)
import sys, pymupdf
def check(pdf):
    d = pymupdf.open(pdf); n = 0
    for i, p in enumerate(d):
        h = p.rect.height; lines = []
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                y = l['bbox'][3]
                if h * .07 < y < h * .98 and l['spans']:
                    lines.append((y, max(s['size'] for s in l['spans']), ''.join(s['text'] for s in l['spans']).strip()))
        if not lines: continue
        txt = ' '.join(t for _, _, t in lines)
        if 'Contents' in txt[:200] or txt.count('. . .') > 3: continue
        y, size, t = max(lines)
        if size > 12.5 and y > h * .70:
            print(f'page {i + 1}: heading at the foot: {t[:60]}'); n += 1
        elif y > h * .70 and (t in ('C code', 'HTML code', 'SQL', 'Result', 'Output') or t.startswith(('C code (', 'C code')) and len(t) < 40
                              or t.endswith(('.c', '.html', '.sql'))):
            print(f'page {i + 1}: code strip alone at the foot: {t[:60]}'); n += 1
    print(n, 'strand(s)')
check(sys.argv[1])
