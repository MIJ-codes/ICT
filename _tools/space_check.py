# Empty space finder (Miad, 2026-12-25: "reduce the space").
#   python _tools/space_check.py X.pdf        blank page feet (rendered pixels), largest first
#   python _tools/space_check.py --html       stacked browser outputs whose content fills under half the width
import sys, os, re, glob
from PIL import Image, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

def feet(pdf, mincm=3.0):
    import pymupdf
    doc = pymupdf.open(pdf); out = []
    for i, page in enumerate(doc):
        pix = page.get_pixmap(matrix=pymupdf.Matrix(1, 1))
        im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples).convert('L')
        h = im.height; foot = int(h * 0.93)          # above the footer line
        body = im.crop((40, int(h * 0.07), im.width - 40, foot)).point(lambda v: 255 if v < 235 else 0)
        bb = body.getbbox()
        if not bb: continue
        gap = (body.height - bb[3]) / 72 * 2.54
        if gap >= mincm and i + 1 < len(doc): out.append((round(gap, 1), i + 1))
    for g, p in sorted(out, reverse=True): print(f'page {p:3d}: {g} cm empty at the foot')

def html():
    import pymupdf
    tex = open(os.path.join(ROOT, 'Chapters', 'Ch04 Introduction to Web Design and HTML', 'Notes', 'Chapter4_Web_Design_HTML.tex'), encoding='utf-8').read()
    for m in re.finditer(r'\\htmlex(?:\[(\w+)\])?\{([^}]+)\}', tex):
        mode, stem = m.group(1) or 'pair', m.group(2)
        f = os.path.join(ROOT, 'Figures', 'ch4', 'html', stem + '.pdf')
        if not os.path.exists(f): continue
        p = pymupdf.open(f)[0]; pix = p.get_pixmap(matrix=pymupdf.Matrix(1, 1))
        im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
        bg = Image.new('RGB', im.size, im.getpixel((im.width - 1, im.height - 1)))
        bb = ImageChops.difference(im, bg).convert('L').point(lambda v: 255 if v > 8 else 0).getbbox()
        if bb and bb[2] / im.width < .5:
            print(f'{stem:22s} {mode:5s} content {bb[2] / im.width:.0%} of the width, {im.height} px tall')

if __name__ == '__main__':
    html() if sys.argv[1] == '--html' else feet(sys.argv[1])
