# Real browser outputs for Chapter 4. Run: python _tools/html_shots.py [stem ...]
# Each html/NN_name.html is opened in one headless Chrome (_tools/html_shots.mjs) and printed twice to vector PDF:
#   Figures/ch4/html/NN_name.pdf       a 700-px window, shown full width (stacked under the code)
#   Figures/ch4/html/NN_name_half.pdf  a 330-px window, shown half width (beside the code)
# Each PDF is cropped to its content (below the last thing on the page, 12 px are kept).
# so the page text comes out at about the size of the body text in both. A page wider than the window
# (a wide table) gets a window just wide enough.
# A file that is only body content (does not start with <!DOCTYPE, <html or <frameset) is wrapped in the
# standard skeleton below before rendering; the listing in the notes shows the file as written.
import os, sys, glob, subprocess, tempfile, json
from PIL import Image, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', 'html'))
OUT = os.path.normpath(os.path.join(HERE, '..', 'Figures', 'ch4', 'html'))
CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
WIDTH = 700                       # CSS pixels, full width
HALF = 330                        # CSS pixels, half width
WIDE = {'42_div_layout': 760}   # pages that need a wider window (project/ pages are 760 too)
WAIT = {'15_marquee': 3000, 'project/index': 6000}       # ms of page time before the shot (moving text)
HEIGHT = {'25_bg_image': 150, '29_frameset': 200}   # pages that fill the window: fixed height (CSS px)
SKELETON = '<!DOCTYPE html>\n<html>\n<head>\n<meta charset="UTF-8">\n<title>{t}</title>\n</head>\n<body>\n{b}\n</body>\n</html>\n'
os.makedirs(OUT, exist_ok=True)

def title_of(text, stem):
    if '<title>' in text: return text.split('<title>')[1].split('</title>')[0].strip()
    return stem + '.html'

def prepare(path, jobs, temps):
    stem = os.path.relpath(path, SRC)[:-5].replace('\\', '/')   # e.g. 12_style or project/index
    name = os.path.basename(stem)
    text = open(path, encoding='utf-8').read()
    full = text.lstrip().lower().startswith(('<!doctype', '<html', '<frameset'))
    page = path
    if not full:
        page = os.path.join(os.path.dirname(path), '_render_' + name + '.html')
        open(page, 'w', encoding='utf-8').write(SKELETON.format(t=name + '.html', b=text.rstrip()))
        temps.append(page)
    url = 'file:///' + page.replace('\\', '/')
    png = os.path.join(OUT, stem + '.pdf')
    os.makedirs(os.path.dirname(png), exist_ok=True)
    w = 760 if stem.startswith('project/') else WIDE.get(stem, WIDTH)
    jobs.append({'url': url, 'out': png, 'width': w, 'wait': WAIT.get(stem, 700), 'height': HEIGHT.get(stem, 0)})
    if not stem.startswith('project/'):
        jobs.append({'url': url, 'out': os.path.join(OUT, stem + '_half.pdf'), 'width': HALF,
                     'wait': WAIT.get(stem, 700), 'height': HEIGHT.get(stem, 0)})
    return stem, title_of(text, name)

def crop(pdf, fixed):
    # render the PDF (2 px per CSS px), find the last row with content, cut the page there (+12 CSS px)
    import pymupdf
    doc = pymupdf.open(pdf); page = doc[0]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(8 / 3, 8 / 3))        # 1 pt = 4/3 CSS px; x2
    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    r = page.rect
    if fixed:
        bottom = fixed * 0.75
    else:
        # the page colour is taken a little above the bottom edge: the last rows of the print may be paper white
        im = im.crop((0, 0, im.width - 4, im.height - 16))
        bg = Image.new('RGB', im.size, im.getpixel((im.width - 1, im.height - 1)))
        box = ImageChops.difference(im, bg).getbbox()
        bottom = min(r.height, ((box[3] if box else 60) + 24) * 3 / 8)
        bottom = max(bottom, 40 * 0.75)
    page.set_mediabox(pymupdf.Rect(0, r.height - bottom, r.width, r.height))
    out = pdf + '.tmp'; doc.save(out, garbage=3, deflate=True); doc.close(); os.replace(out, pdf)
    if not pdf.endswith('_half.pdf'):
        doc = pymupdf.open(pdf); pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(8 / 3, 8 / 3))
        im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples); doc.close()
        splits(im, pdf[:-4] + '_splits.tex', fixed)

def splits(im, out, fixed):
    # Rows where the page may be cut when it does not fit under its code (style/ict.tex, \htmlex):
    # the middle of every band of empty background at least 12 px (6 CSS px) tall, not near the top or bottom.
    # Written as \def\ictwebpx{height}\def\ictwebsplits{row,row,...} (pixels of the PNG).
    rows = []
    if not fixed:
        bgc = im.getpixel((im.width - 1, im.height - 1))
        diff = ImageChops.difference(im, Image.new('RGB', im.size, bgc)).convert('L').point(lambda v: 255 if v > 8 else 0)
        empty = [diff.crop((0, y, im.width, y + 1)).getbbox() is None for y in range(im.height)]
        y = 0
        while y < im.height:
            if empty[y]:
                z = y
                while z < im.height and empty[z]:
                    z += 1
                if z - y >= 12 and y > 80 and z < im.height - 40:
                    rows.append((y + z) // 2)
                y = z
            else:
                y += 1
    # no cut right after a short block (a heading): it stays with what follows it
    keep, prev = [], 0
    for r in rows:
        if r - prev >= 100:
            keep.append(r)
        prev = r
    rows = keep
    open(out, 'w').write('\\def\\ictwebpx{%d}\\def\\ictwebsplits{%s}\n' % (im.height, ','.join(map(str, rows))))

if __name__ == '__main__':
    stems = sys.argv[1:]
    files = [os.path.join(SRC, s + '.html') for s in stems] if stems else sorted(glob.glob(os.path.join(SRC, '[0-9]*.html'))) + sorted(glob.glob(os.path.join(SRC, 'project', '*.html')))
    jobs, temps = [], []
    for f in files: print(*prepare(f, jobs, temps))
    jf = os.path.join(tempfile.gettempdir(), 'ict_html_jobs.json')
    json.dump(jobs, open(jf, 'w'))
    r = subprocess.run(['node', os.path.join(HERE, 'html_shots.mjs'), jf], capture_output=True, text=True, timeout=1800)
    print(r.stdout, r.stderr[-2000:])
    for t in temps: os.remove(t)
    for j in jobs: crop(j['out'], j['height'])
