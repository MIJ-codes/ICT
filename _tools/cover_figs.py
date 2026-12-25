# Cover art (Miad's cover design, redrawn as SVG). Run from the template folder:
# python _tools/cover_figs.py            -> all pieces
# python _tools/cover_figs.py bg         -> only the pieces named
# Writes Figures/cover/cover_*.svg/.pdf/.png (through figlib.save).
# For a new course: set the two faint words of the background below. A course picture for the
# middle of the cover (cover_hero) is drawn separately for each course; see CLAUDE.md.
import sys, math
from figlib import o, save

NAVY, TEAL, CYAN, GREEN = '#102A43', '#007C89', '#00A8C6', '#2F9E44'
AMBER, ORANGE, RED, MUTED = '#F59F00', '#F76707', '#E03131', '#607080'
PURPLE = '#7048E8'
BG, PGREEN, PCYAN, PAMBER, PPURP, PORANGE = '#EEF8FA', '#E7F8EF', '#E5F9FD', '#FFF4D6', '#F0EBFF', '#FFEDE0'
FONT = 'Segoe UI, Verdana, Arial'
BG_WORD_LEFT = ''    # faint word on the left of the background, e.g. 'PSTN | ISDN'
BG_WORD_RIGHT = ''   # faint word on the right, e.g. 'VOICE | DATA | SWITCH'


def a(s): o.append(s)
def line(x1, y1, x2, y2, c, w=2, extra=''): a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>')
def path(d, c, w=2, fill='none', extra=''): a(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
def circle(x, y, r, fill, stroke='none', w=0, extra=''): a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>')
def rect(x, y, w, h, fill, stroke='none', sw=0, rx=0, extra=''): a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def text(x, y, s, size, c=NAVY, weight='bold', anchor='middle', extra=''): a(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{c}" text-anchor="{anchor}" letter-spacing="0.6" {extra}>{s}</text>')
def hexagon(x, y, r, stroke, w=1.5, fill='none', extra=''):
    pts = ' '.join(f'{x + r * math.cos(math.radians(60 * k)):.2f},{y + r * math.sin(math.radians(60 * k)):.2f}' for k in range(6))
    a(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>')
def diamond(x, y, r, fill): a(f'<path d="M{x - r} {y} L{x} {y - r * .8} L{x + r} {y} L{x} {y + r * .8} Z" fill="{fill}"/>')
def pad(x, y, c, r=5): circle(x, y, r, 'white', c, 1.8); circle(x, y, r * .42, c)
def g(t): a(f'<g transform="{t}">')
def end(): a('</g>')


# ------------------------------------------------------------------ page background (A4)
# Miad's original TikZ background, redrawn 1:1 (1 cm = 37.8 px). TikZ y goes up, SVG y goes down.
CM = 37.8
def pt(v): return v * 1.333        # TikZ line width in pt -> px


def corner():
    # Miad's \circuitcorner, drawn at the top-left; the other corners are mirror copies,
    # so all four stay whole on the page (the TikZ rotation pushed two of them off it).
    def P(pts, c, w): path('M' + ' L'.join(f'{x * CM:.1f} {-y * CM:.1f}' for x, y in pts), c, pt(w))
    P([(0, 0), (2.55, 0), (2.55, -0.45), (3.25, -0.45)], TEAL, 2.0)
    P([(0, -0.38), (1.62, -0.38), (1.62, -1.18), (2.55, -1.18)], CYAN, 1.1)
    P([(0, 0.33), (1.1, 0.33), (1.1, -0.92), (1.72, -0.92)], GREEN, 1.0)
    P([(0, -0.75), (0.72, -0.75), (0.72, -1.55)], AMBER, 0.9)
    for (x, y), c in [((2.55, 0), TEAL), ((3.25, -0.45), CYAN), ((2.55, -1.18), GREEN), ((1.72, -0.92), AMBER), ((0.72, -1.55), ORANGE)]:
        circle(x * CM, -y * CM, 0.11 * CM, BG, c, pt(0.75)); circle(x * CM, -y * CM, 0.038 * CM, c, extra='opacity="0.7"')
    hexagon(2.2 * CM, 1.75 * CM, 0.21 * CM, TEAL, pt(0.6), extra='opacity="0.55"')


def bg():
    W, H = 794, 1123
    cx, cy = W / 2, H / 2
    def at(x, y): return cx + x * CM, cy - y * CM
    # watermark texture (opacity 0.075 like the TikZ)
    a('<g opacity="0.075">')
    for i in range(-7, 8):
        for j in range(-10, 11):
            circle(*at(i * 1.2 - 0.2 if False else -8.2 + (i + 7) * 1.2, -12.4 + (j + 10) * 1.2), 0.022 * CM, TEAL)
    for x, y, sz in [(-6, 8, 1.4), (6, 8.7, 1.2), (-7, -8.4, 1.25), (6.8, -8.0, 1.55), (0, 10.5, 1.05), (0, -10.5, 1.25),
                     (-6.4, -2.6, 1.1), (6.6, 3.2, 1.0), (-3.2, -12.0, 0.9), (3.4, 12.0, 0.9)]:
        hexagon(*at(x, y), sz / 2 * CM, NAVY, pt(1.2))
    for r in (1.4, 2.15, 2.9):
        x0, y0 = at(-6.7, 0.8); R = r * CM; t = math.radians(35)
        path(f'M{x0 + R * math.cos(t):.1f} {y0 - R * math.sin(t):.1f} A{R:.1f} {R:.1f} 0 0 1 {x0 + R * math.cos(t):.1f} {y0 + R * math.sin(t):.1f}', NAVY, pt(0.7))
        x0, y0 = at(6.7, -0.8)
        path(f'M{x0 - R * math.cos(t):.1f} {y0 - R * math.sin(t):.1f} A{R:.1f} {R:.1f} 0 0 0 {x0 - R * math.cos(t):.1f} {y0 + R * math.sin(t):.1f}', NAVY, pt(0.7))
    x, y = at(-5.8, 1.2); a(f'<text x="{x}" y="{y}" font-family="Consolas, Courier New, monospace" font-size="20" font-weight="bold" fill="{NAVY}" text-anchor="middle" transform="rotate(-16 {x} {y})">{BG_WORD_LEFT}</text>')
    x, y = at(5.8, -1.1); a(f'<text x="{x}" y="{y}" font-family="Consolas, Courier New, monospace" font-size="18.6" font-weight="bold" fill="{NAVY}" text-anchor="middle" transform="rotate(15 {x} {y})">{BG_WORD_RIGHT}</text>')
    a('</g>')
    # side rails (opacity 0.18 like the TikZ)
    a('<g opacity="0.18">')
    for s, x0 in [(1, 0), (-1, W)]:
        line(x0 + s * 0.40 * CM, cy - 11.9 * CM, x0 + s * 0.40 * CM, cy + 11.9 * CM, TEAL, pt(3.2))
        line(x0 + s * 0.72 * CM, cy - 11.9 * CM, x0 + s * 0.72 * CM, cy + 11.9 * CM, CYAN, pt(1.1))
        for yy in (-10, -7, -4, -1, 2, 5, 8, 11):
            circle(x0 + s * 0.40 * CM, cy - yy * CM, 0.075 * CM, TEAL)
            line(x0 + s * 0.50 * CM, cy - yy * CM, x0 + s * 1.05 * CM, cy - yy * CM, GREEN, pt(0.55))
    a('</g>')
    # the four corners, 0.75 cm in and 0.72 cm down from each corner
    for sx, sy, tx, ty in [(1, 1, 0.75 * CM, 0.72 * CM), (-1, 1, W - 0.75 * CM, 0.72 * CM),
                           (1, -1, 0.75 * CM, H - 0.72 * CM), (-1, -1, W - 0.75 * CM, H - 0.72 * CM)]:
        g(f'translate({tx:.1f} {ty:.1f}) scale({sx} {sy})'); corner(); end()
    save('cover/cover_bg', W, H, BG)


# ------------------------------------------------------------------ divider
def divider():
    W, H = 760, 34; cx, cy = W / 2, H / 2
    a(f'<defs><linearGradient id="fl" x1="0" x2="1"><stop offset="0" stop-color="{TEAL}" stop-opacity="0"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0.75"/></linearGradient>'
      f'<linearGradient id="fr" x1="1" x2="0"><stop offset="0" stop-color="{TEAL}" stop-opacity="0"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0.75"/></linearGradient>'
      f'<linearGradient id="cl" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0.85"/></linearGradient>'
      f'<linearGradient id="cr" x1="1" x2="0"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0.85"/></linearGradient></defs>')
    rect(20, cy - 1.2, cx - 58, 2.4, 'url(#fl)'); rect(cx + 38, cy - 1.2, cx - 58, 2.4, 'url(#fr)')
    rect(90, cy + 6, cx - 125, 1.3, 'url(#cl)'); rect(cx + 35, cy + 6, cx - 125, 1.3, 'url(#cr)')
    for k, x in enumerate([110, 175, 240, 300, W - 300, W - 240, W - 175, W - 110]):
        circle(x, cy, 4, 'white', GREEN, 1.4); circle(x, cy, 1.7, GREEN)
    for x in [205, 270, W - 270, W - 205]: diamond(x, cy + 6.6, 4.5, ORANGE)
    path(f'M{cx - 34} {cy} L{cx - 14} {cy - 10} H{cx + 14} L{cx + 34} {cy} L{cx + 14} {cy + 10} H{cx - 14} Z', AMBER, 1.8, 'white')
    circle(cx, cy, 4.2, NAVY); circle(cx - 20, cy, 1.8, ORANGE); circle(cx + 20, cy, 1.8, ORANGE)
    save('cover/cover_divider', W, H, 'none')


# ------------------------------------------------------------------ bottom ornament: Miad's original, redrawn 1:1
def bottom():
    W, H = 15.6 * CM, 1.0 * CM
    def at(x, y): return W / 2 + x * CM, H / 2 - y * CM
    def P(pts, c, w): path('M' + ' L'.join('%.1f %.1f' % at(x, y) for x, y in pts), c, pt(w))
    P([(-7.6, 0), (7.6, 0)], TEAL, 2.0)
    P([(-6.5, 0.2), (6.5, 0.2)], CYAN, 0.95)
    P([(-5.2, -0.2), (5.2, -0.2)], GREEN, 0.75)
    for k in range(18):
        x = -7 + k * 0.8
        if x > 7.01: break
        a('<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s"/>' % (*at(x, 0), *at(x + .07, .08), *at(x + .14, 0), *at(x + .07, -.08), AMBER))
    for k in range(7):
        x = -4.8 + k * 1.6
        circle(*at(x, 0.2), 0.09 * CM, BG, TEAL, pt(0.65)); circle(*at(x, 0.2), 0.035 * CM, CYAN)
        P([(x, -0.2), (x + .28, -.42), (x + .66, -.42)], ORANGE, 0.55)
        circle(*at(x + .66, -.42), 0.035 * CM, ORANGE)
    hexagon(*at(0, 0), 0.24 * CM, NAVY, pt(0.8), BG)
    circle(*at(0, 0), 0.05 * CM, GREEN)
    save('cover/cover_bottom', W, H, 'none')


# ------------------------------------------------------------------ the Qur'an line (Arabic needs a browser to join the letters)
def verse():
    W, H = 640, 56
    text(W / 2, 40, 'وَلَا تَهِنُوا۟ وَلَا تَحْزَنُوا۟ وَأَنتُمُ ٱلْأَعْلَوْنَ إِن كُنتُم مُّؤْمِنِينَ', 30, TEAL, 'normal',
         extra='direction="rtl" font-family="Arial" letter-spacing="0"')
    o[-1] = o[-1].replace(f'font-family="{FONT}" ', '')
    save('cover/cover_verse', W, H, 'none')


ALL = {'bg': bg, 'divider': divider, 'bottom': bottom, 'verse': verse}
for k in (sys.argv[1:] or ALL):
    ALL[k]()
