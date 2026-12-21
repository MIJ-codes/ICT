# Icons and depth for figures (all chapters). Every icon is drawn in a 100 x 100 box and placed with
# its centre at (x, y), scaled by s (s=1 -> 100 px). c = main colour, f = light fill. Pure vector: crisp in the PDF.
from figlib import o, T, rect

DARK = '#2b3943'
def _g(x, y, s): o.append(f'<g transform="translate({x - 50 * s:.1f} {y - 50 * s:.1f}) scale({s})">')
def _e(): o.append('</g>')
def _p(d, fill='none', stroke='none', w=0, extra=''):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')
def _r(x, y, w, h, fill, rx=0, stroke='none', sw=0):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def _c(cx, cy, r, fill, stroke='none', sw=0):
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def _t(x, y, s, z, c, b='bold', fam='DejaVu Sans, Verdana, Arial'):
    o.append(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{z}" font-weight="{b}" fill="{c}" text-anchor="middle">{s}</text>')

# ---- depth -------------------------------------------------------------------------------------
def shadow(x, y, w, h, r=10, d=5):
    """A soft shadow under a box: draw it first, then the box."""
    for k, a in ((d + 2, .05), (d, .08), (d - 2, .08)):
        _r(x + k * .6, y + k, w, h, f'rgba(30,45,60,{a})', r)
def card(x, y, w, h, f, s, r=12, sw=2.4):
    """A box with a shadow and a coloured top strip: looks like a raised card."""
    shadow(x, y, w, h, r); rect(x, y, w, h, f, s, r, sw)
def badge(x, y, txt, c, z=15):
    """A small coloured pill with white text, centred at (x, y)."""
    w = len(txt) * z * .62 + 18
    _r(x - w / 2, y - z * .85, w, z * 1.7, c, z * .85); _t(x, y + z * .36, txt, z, 'white')

# ---- devices -----------------------------------------------------------------------------------
def monitor(x, y, s, c, page=True):
    _g(x, y, s)
    _r(6, 10, 88, 62, c, 7); _r(11, 15, 78, 52, 'white', 3)
    if page:   # a tiny web page on the screen
        _r(11, 15, 78, 9, '#e3e8ee', 3); _c(17, 19.5, 2, '#ef7d1a'); _c(23, 19.5, 2, '#f2c12e'); _c(29, 19.5, 2, '#16a06a')
        _r(17, 30, 40, 6, c, 2); _r(17, 41, 66, 4, '#cfd6dd', 2); _r(17, 49, 58, 4, '#cfd6dd', 2); _r(17, 57, 46, 4, '#cfd6dd', 2)
    _p('M41 72 H59 L63 86 H37 Z', DARK); _r(26, 85, 48, 7, DARK, 3.5)
    _e()
def laptop(x, y, s, c):
    _g(x, y, s)
    _r(16, 16, 68, 48, c, 5); _r(21, 21, 58, 38, 'white', 2)
    _r(21, 21, 58, 7, '#e3e8ee', 2); _r(26, 33, 30, 5, c, 2); _r(26, 43, 46, 3.5, '#cfd6dd', 2); _r(26, 50, 38, 3.5, '#cfd6dd', 2)
    _p('M4 66 H96 L90 78 Q89 80 86 80 H14 Q11 80 10 78 Z', DARK); _r(42, 66, 16, 3, '#8996a1', 1.5)
    _e()
def mobile(x, y, s, c):
    _g(x, y, s)
    _r(28, 4, 44, 92, DARK, 9); _r(32, 12, 36, 72, c, 3); _r(44, 7, 12, 2.5, '#8996a1', 1.2); _c(50, 89, 3, '#8996a1')
    _e()
def server(x, y, s, c, units=3):
    _g(x, y, s)
    h = 84 / units
    for i in range(units):
        y0 = 8 + i * h
        _r(14, y0, 72, h - 5, c, 5); _r(14, y0, 72, (h - 5) * .45, 'rgba(255,255,255,0.18)', 5)
        _c(25, y0 + (h - 5) / 2, 3.4, '#4be08a'); _c(35, y0 + (h - 5) / 2, 3.4, '#f2c12e')
        for k in range(4): _r(50 + k * 8, y0 + (h - 5) / 2 - 6, 4, 12, 'rgba(255,255,255,0.55)', 2)
    _e()
def database(x, y, s, c):
    _g(x, y, s)
    _p('M14 20 V80 A36 12 0 0 0 86 80 V20 Z', c)
    for yy in (40, 60): _p(f'M14 {yy} A36 12 0 0 0 86 {yy}', 'none', 'white', 2.6)
    o.append(f'<ellipse cx="50" cy="20" rx="36" ry="12" fill="{c}" stroke="white" stroke-width="2.6"/>')
    o.append('<ellipse cx="50" cy="20" rx="36" ry="12" fill="rgba(255,255,255,0.35)"/>')
    _e()

# ---- things ------------------------------------------------------------------------------------
def globe(x, y, s, c, f='white'):
    _g(x, y, s)
    _c(50, 50, 40, f, c, 4.5)
    o.append(f'<ellipse cx="50" cy="50" rx="17" ry="40" fill="none" stroke="{c}" stroke-width="3.2"/>')
    _p('M10 50 H90', 'none', c, 3.2); _p('M16 30 Q50 38 84 30', 'none', c, 3.2); _p('M16 70 Q50 62 84 70', 'none', c, 3.2)
    _p('M50 10 V90', 'none', c, 3.2)
    _e()
def doc(x, y, s, c, label='', f='white'):
    """A page with a folded corner and a coloured label (e.g. HTML, PHP)."""
    _g(x, y, s)
    _p('M20 6 H62 L82 26 V94 H20 Z', f, c, 4); _p('M62 6 V26 H82', '#eef1f4', c, 4)
    for k, w in enumerate((44, 50, 36, 48)): _r(29, 38 + k * 10, w, 4, '#cfd6dd', 2)
    if label:
        w = max(34, len(label) * 11 + 12); _r(51 - w / 2, 64, w, 22, c, 5); _t(51, 80, label, 15, 'white')
    _e()
def folder(x, y, s, c):
    _g(x, y, s)
    _p('M8 22 Q8 16 14 16 H38 L46 25 H86 Q92 25 92 31 V82 Q92 88 86 88 H14 Q8 88 8 82 Z', c)
    _p('M8 38 Q8 33 14 33 H86 Q92 33 92 38 V82 Q92 88 86 88 H14 Q8 88 8 82 Z', 'rgba(255,255,255,0.28)')
    _e()
def person(x, y, s, c):
    _g(x, y, s)
    _c(50, 30, 18, c); _p('M16 92 Q16 56 50 56 Q84 56 84 92 Z', c)
    _e()
def envelope(x, y, s, c, f='white'):
    _g(x, y, s)
    _r(8, 22, 84, 58, f, 7, c, 4.5); _p('M11 26 L50 56 L89 26', 'none', c, 4.5)
    _e()
def lock(x, y, s, c):
    _g(x, y, s)
    _p('M32 46 V34 A18 18 0 0 1 68 34 V46', 'none', DARK, 8); _r(22, 44, 56, 46, c, 7)
    _c(50, 62, 6, 'white'); _r(47, 63, 6, 14, 'white', 2)
    _e()
def magnifier(x, y, s, c):
    _g(x, y, s)
    _c(42, 42, 27, 'white', c, 8); _p('M62 62 L88 88', 'none', DARK, 13)
    _e()
def cloud(x, y, s, c, arrow=None):
    """A cloud; arrow='up' or 'down' draws an upload or download arrow in it."""
    _g(x, y, s)
    _p('M26 78 A18 18 0 0 1 24 42 A24 24 0 0 1 70 34 A20 20 0 0 1 76 78 Z', c)
    if arrow == 'up': _p('M50 70 V48 M40 57 L50 47 L60 57', 'none', 'white', 6)
    if arrow == 'down': _p('M50 46 V68 M40 59 L50 69 L60 59', 'none', 'white', 6)
    _e()
def code(x, y, s, c):
    """A code window: </> on a dark screen."""
    _g(x, y, s)
    _r(6, 14, 88, 72, DARK, 8); _r(6, 14, 88, 14, c, 8); _r(6, 22, 88, 6, c)
    for k, cc in enumerate(('#ef7d1a', '#f2c12e', '#16a06a')): _c(16 + k * 9, 21, 2.6, cc)
    _t(50, 70, '&lt;/&gt;', 30, '#7fd4ff', fam='Consolas, DejaVu Sans Mono, monospace')
    _e()
def book(x, y, s, c):
    """An address book (used for DNS: names to numbers)."""
    _g(x, y, s)
    _r(20, 8, 62, 84, c, 6); _r(20, 8, 12, 84, 'rgba(0,0,0,0.22)', 6)
    _r(40, 24, 34, 22, 'white', 3); _t(57, 40, 'A→1', 13, c)
    for k in range(3): _r(40, 56 + k * 9, 32, 3.5, 'rgba(255,255,255,0.7)', 2)
    _e()
def tag(x, y, s, c, txt='.com'):
    """A name tag (used for a domain name)."""
    _g(x, y, s)
    _p('M8 34 Q8 26 16 26 H72 L94 50 L72 74 H16 Q8 74 8 66 Z', c); _c(78, 50, 5, 'white')
    _t(40, 57, txt, 19, 'white')
    _e()

# ---- windows (absolute size, not scaled) --------------------------------------------------------
def browser(x, y, w, h, url='', c='#2f7fd0', title=''):
    """A browser window frame at (x, y) with size w x h. Draw the page content inside after it."""
    shadow(x, y, w, h, 10)
    rect(x, y, w, h, 'white', '#8996a1', 10, 2)
    o.append(f'<path d="M{x} {y + 34} V{y + 10} Q{x} {y} {x + 10} {y} H{x + w - 10} Q{x + w} {y} {x + w} {y + 10} V{y + 34} Z" fill="#e3e8ee"/>')
    for k, cc in enumerate(('#ef7d1a', '#f2c12e', '#16a06a')): _c(x + 16 + k * 14, y + 17, 5, cc)
    if url:
        _r(x + 70, y + 7, w - 86, 20, 'white', 10)
        o.append(f'<text x="{x + 82}" y="{y + 22}" font-family="Consolas, DejaVu Sans Mono, monospace" font-size="13" fill="#5b6873">{url}</text>')
    o.append(f'<path d="M{x} {y + 34} H{x + w}" stroke="#c4ccd4" stroke-width="1.5"/>')
