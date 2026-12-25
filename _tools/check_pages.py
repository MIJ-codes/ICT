# Finds layout problems in a built PDF. Run: python _tools/check_pages.py "Chapters/Ch04 .../Notes/Chapter4_Web_Design_HTML.pdf"
# 1. A "lonely caption": a page that starts with a repeated table header followed at once by "Table N.M:".
#    longtable does this when a table ends exactly at the bottom of a page. Fix: put
#    \enlargethispage{2\baselineskip} just before that table, so its caption fits on the page before.
import sys, re, pymupdf
WATERMARK = ('CUET', 'MMIJ', 'M-M-I-J', 'M+M+I+J', 'M.M.I.J', 'M/M/I/J', '[M][M]')
doc = pymupdf.open(sys.argv[1]); found = 0
def body(page):
    lines = [l.strip() for l in page.get_text().splitlines() if l.strip() and not any(w in l for w in WATERMARK)]
    return [l for l in lines if not l.startswith(('Chapter ', 'Section '))]
prev = []
for i, page in enumerate(doc):
    b = body(page)
    for k in range(min(len(b), 8)):
        if re.match(r'Table \d+\.\d+:', b[k]):
            # lonely if every line above the caption is a repeated header line (also on the page before)
            if all(l in prev for l in b[:k]):
                print(f'page {i + 1}: lonely caption "{b[k]}" (above it: {" | ".join(b[:k])})'); found += 1
            break
    prev = b
print(found, 'problem(s)')
