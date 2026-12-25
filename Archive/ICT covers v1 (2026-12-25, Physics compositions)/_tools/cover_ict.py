# ICT book covers (2026-12-25). Miad: a new cover for ICT, in the vibe of his reference art (flowing dark satin,
# gold jewellery, layered robes, violet glow, one-sided light), that matches ICT. Ornament only: no person is drawn.
# The rules learnt on the Physics covers hold (Physics Claude Notes/_portable/covers/README.md): plain satin (no printed
# fabric pattern), richness from light, crisp shapes (no blurred dots) on a light cover.
# ICT enters through the jewellery: gold circuit traces with round pads (hairpins, embroidery), a chip pendant/brooch.
# Run from Claude Generated/:  python _tools/cover_ict.py [A B C]   -> Figures/cover/ict_{a,b,c}_bg.{svg,pdf,png}
# The texts are placed by \ictcovera / \ictcoverb / \ictcoverc in style/cover.tex.
import math, os, sys, subprocess, tempfile, random
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..', 'Figures', 'cover'))
TMP = tempfile.gettempdir().replace('\\', '/') + '/ictcover/'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
W, H = 794, 1123                    # A4 at 96 px per inch: 1 mm = 3.781 px
MM = W / 210
GOLD, GOLDL, GOLDD = '#D4AF5F', '#F6E3A8', '#8E6A22'
o = []
def a(s): o.append(s)
def P(pts): return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)

def lin(id_, stops, x1, y1, x2, y2):
    a(f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" gradientUnits="userSpaceOnUse">' +
      ''.join(f'<stop offset="{p}" stop-color="{c}" stop-opacity="{op}"/>' for p, c, op in stops) + '</linearGradient>')
def rad(id_, stops, cx=.5, cy=.5, r=.5):
    a(f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">' +
      ''.join(f'<stop offset="{p}" stop-color="{c}" stop-opacity="{op}"/>' for p, c, op in stops) + '</radialGradient>')
def glow(x, y, rx, ry, g, op=1): a(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{g})" opacity="{op}"/>')

def bez(p, t):
    u = 1 - t
    return tuple(u**3 * p[0][i] + 3 * u * u * t * p[1][i] + 3 * u * t * t * p[2][i] + t**3 * p[3][i] for i in (0, 1))
def lerp(p, q, s): return (p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * s)

def silk(top, bot, base, sheen, rim, n=160):
    """A plain satin band between two Bezier edges: fill, soft folds of light, a lit rim (as on the Physics covers)."""
    def edge(s): c = [lerp(top[k], bot[k], s) for k in range(4)]; return [bez(c, k / n) for k in range(n + 1)]
    def band(s1, s2): return P(edge(s1) + edge(s2)[::-1]) + ' Z'
    a(f'<path d="{band(0, 1)}" fill="url(#{base})"/>')
    for sc, hw, op in [(.14, .09, .9), (.38, .05, .5), (.64, .10, .7), (.88, .04, .35)]:
        for f in (1, .6, .3):
            a(f'<path d="{band(max(sc - hw * f, 0), min(sc + hw * f, 1))}" fill="url(#{sheen})" opacity="{op / 2:.2f}"/>')
    for w, op in [(16, .06), (8, .11), (3, .32), (1.2, .8)]:
        a(f'<path d="{P(edge(0))}" fill="none" stroke="{rim}" stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>')
    return edge

def sparkle(x, y, r, c='#FFFFFF', op=.9, outline=False):
    q = r * .22
    d = f'M{x} {y - r} Q{x + q} {y - q} {x + r} {y} Q{x + q} {y + q} {x} {y + r} Q{x - q} {y + q} {x - r} {y} Q{x - q} {y - q} {x} {y - r} Z'
    a(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.1" opacity="{op}"/>' if outline else f'<path d="{d}" fill="{c}" opacity="{op}"/>')

def trace(pts, w=2.4, pad=4.6, glowc=None, grad='goldline', ends=(True, True)):
    """A gold circuit trace: a polyline with 45-degree bends, round pads at its ends, a soft glow under it."""
    d = P(pts)
    if glowc:
        for gw, op in [(14, .06), (7, .12)]:
            a(f'<path d="{d}" fill="none" stroke="{glowc}" stroke-width="{gw}" opacity="{op}" stroke-linejoin="round" stroke-linecap="round"/>')
    a(f'<path d="{d}" fill="none" stroke="{GOLDD}" stroke-width="{w + 1.2}" stroke-linejoin="round" stroke-linecap="round" opacity=".7"/>')
    a(f'<path d="{d}" fill="none" stroke="url(#{grad})" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    for (x, y), on in zip((pts[0], pts[-1]), ends):
        if on: pin(x, y, pad)

def pin(x, y, r):
    """A gold sphere: the round pad at a trace end (a hairpin's ball end)."""
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 1.9:.1f}" fill="url(#padglow)"/>')
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#sphere)" stroke="{GOLDD}" stroke-width=".8"/>')
    a(f'<circle cx="{x - r * .32:.1f}" cy="{y - r * .36:.1f}" r="{r * .3:.1f}" fill="#FFFBEA" opacity=".85"/>')

def bus(start, segs, n, gap, **k):
    """n parallel traces: start point, then a list of (dx, dy) moves for the first trace; the others are offset
    sideways so that the bends stay parallel."""
    base = [start]
    for dx, dy in segs: base.append((base[-1][0] + dx, base[-1][1] + dy))
    out = []
    for i in range(n):
        off = (i - (n - 1) / 2) * gap
        pts = []
        for j, (x, y) in enumerate(base):
            # offset each vertex along the bisector of its two segments
            if j == 0: dx, dy = base[1][0] - x, base[1][1] - y
            elif j == len(base) - 1: dx, dy = x - base[j - 1][0], y - base[j - 1][1]
            else:
                ax, ay = x - base[j - 1][0], y - base[j - 1][1]; bx, by = base[j + 1][0] - x, base[j + 1][1] - y
                la, lb = math.hypot(ax, ay), math.hypot(bx, by); dx, dy = ax / la + bx / lb, ay / la + by / lb
            L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
            s = 1
            if 0 < j < len(base) - 1:
                ax, ay = x - base[j - 1][0], y - base[j - 1][1]; la = math.hypot(ax, ay)
                s = 1 / max(abs((-ay / la) * nx + (ax / la) * ny), .3)
            pts.append((x + nx * off * s, y + ny * off * s))
        out.append(pts); trace(pts, **k)
    return out

def chip(cx, cy, s, body='#1B0F2C', die='chipdie', rot=0):
    """A chip as jewellery: a dark enamel body in a gold bezel, gold legs on four sides, a lit gold die."""
    a(f'<g transform="translate({cx} {cy}) rotate({rot})">')
    a(f'<rect x="{-s * .9}" y="{-s * .9}" width="{s * 1.8}" height="{s * 1.8}" rx="{s * .25}" fill="url(#padglow)" opacity=".9"/>')
    n, L = 5, s * .22
    for side in range(4):
        a(f'<g transform="rotate({90 * side})">')
        for k in range(n):
            x = -s * .42 + k * s * .84 / (n - 1)
            a(f'<rect x="{x - s * .045:.1f}" y="{-s * .5 - L:.1f}" width="{s * .09:.1f}" height="{L:.1f}" rx="{s * .03:.1f}" fill="url(#goldline)" stroke="{GOLDD}" stroke-width=".5"/>')
            a(f'<circle cx="{x:.1f}" cy="{-s * .5 - L:.1f}" r="{s * .055:.1f}" fill="url(#sphere)" stroke="{GOLDD}" stroke-width=".4"/>')
        a('</g>')
    a(f'<rect x="{-s / 2}" y="{-s / 2}" width="{s}" height="{s}" rx="{s * .1}" fill="url(#goldline)" stroke="{GOLDD}" stroke-width="1"/>')
    a(f'<rect x="{-s * .43}" y="{-s * .43}" width="{s * .86}" height="{s * .86}" rx="{s * .07}" fill="{body}"/>')
    a(f'<rect x="{-s * .24}" y="{-s * .24}" width="{s * .48}" height="{s * .48}" rx="{s * .04}" fill="url(#{die})" stroke="{GOLDL}" stroke-width=".8"/>')
    for k in range(3):                                  # fine engraved lines on the die
        y = -s * .12 + k * s * .12
        a(f'<path d="M{-s * .16} {y} H{s * .16}" stroke="{GOLDD}" stroke-width=".7" opacity=".55"/>')
    a(f'<path d="M{-s * .43} {-s * .43} L{s * .43} {-s * .43}" stroke="#FFFFFF" stroke-width="1" opacity=".25"/>')
    a(f'<circle cx="{-s * .32}" cy="{-s * .32}" r="{s * .035}" fill="{GOLDL}" opacity=".8"/>')   # pin-1 mark
    a('</g>')

def chain(p, q, r=3.2):
    """A fine gold chain of small oval links from p to q."""
    L = math.hypot(q[0] - p[0], q[1] - p[1]); n = max(int(L / (r * 2.1)), 2)
    ang = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
    for k in range(n + 1):
        x, y = lerp(p, q, k / n)
        rx, ry = (r * 1.25, r * .7) if k % 2 == 0 else (r * .7, r * .5)
        a(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" transform="rotate({ang:.1f} {x:.1f} {y:.1f})" fill="none" stroke="url(#goldline)" stroke-width="1.3"/>')

def hairpin(tail, head, w, flip=False):
    """A gold hairpin: a tapered rod from tail to head with a sphere at the head and circuit filigree (two short
    traces at 45 degrees, ending in small pads) branching off just below the head."""
    (x0, y0), (x1, y1) = tail, head
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -uy, ux
    for gw, op in [(w * 3.2, .07), (w * 1.8, .12)]:
        a(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#FFD98A" stroke-width="{gw}" opacity="{op}" stroke-linecap="round"/>')
    tip = (x0 - ux * 6, y0 - uy * 6)
    body = [tip, (x1 + nx * w / 2, y1 + ny * w / 2), (x1 - nx * w / 2, y1 - ny * w / 2)]
    a(f'<path d="{P(body)} Z" fill="url(#rod)" stroke="{GOLDD}" stroke-width=".7"/>')
    a(f'<path d="M{x0} {y0} L{x1 + nx * w * .15} {y1 + ny * w * .15}" stroke="#FFF8E0" stroke-width=".8" opacity=".7"/>')
    s = -1 if flip else 1
    for d, k in [(.12, 1), (.22, -1)]:                  # filigree: off the rod, a bend, a pad
        bx, by = x1 - ux * L * d, y1 - uy * L * d
        q1 = (bx + nx * 18 * k * s, by + ny * 18 * k * s)
        q2 = (q1[0] + ux * 16, q1[1] + uy * 16)
        trace([(bx, by), q1, q2], w=1.5, pad=3.4, ends=(False, True))
    pin(x1 + ux * w * .9, y1 + uy * w * .9, w * 1.15)

def golddefs():
    lin('goldline', [(0, GOLDD, 1), (.35, GOLDL, 1), (.6, GOLD, 1), (1, GOLDD, 1)], 0, 0, W, H)
    rad('sphere', [(0, '#FFF6D6', 1), (.45, GOLD, 1), (1, GOLDD, 1)], .38, .34, .7)
    rad('padglow', [(0, '#FFD98A', .45), (1, '#FFD98A', 0)])
    rad('chipdie', [(0, '#FFF3C4', 1), (.6, '#E2BE6A', 1), (1, '#A57E2E', 1)], .35, .3, .8)

def save(name):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + ''.join(o) + '</svg>'
    o.clear(); f = os.path.join(OUT, name)
    open(f + '.svg', 'w', encoding='utf-8').write(svg)
    open(TMP + 'c.html', 'w', encoding='utf-8').write(
        f'<meta charset="utf-8"><style>@page{{size:{W}px {H}px;margin:0}}body{{margin:0}}svg{{display:block}}</style>' + svg)
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + TMP + 'chrome',
                    '--print-to-pdf=' + f + '.pdf', 'file:///' + TMP + 'c.html'], capture_output=True, timeout=120)
    import pymupdf
    d = pymupdf.open(f + '.pdf'); d[0].get_pixmap(dpi=110).save(f + '.png'); print(name, len(d), 'page(s)'); d.close()

# ------------------------------------------------------------------------------------------------------------
# A. Gold circuit night: violet night lit from the right, a satin sash sweeping across, a gold circuit hairpin
#    through it, a chip pendant on a fine chain (the verse hangs under it). Title low on the left.
def cover_a():
    rnd = random.Random(11)
    a('<defs>'); golddefs()
    lin('night', [(0, '#170A26', 1), (.55, '#0E0619', 1), (1, '#07030D', 1)], 0, 0, 0, H)
    rad('sideglow', [(0, '#8F5BFF', .5), (.4, '#6E3FD8', .22), (1, '#3A1E7A', 0)])
    rad('lowglow', [(0, '#5B2BB0', .32), (1, '#2A1260', 0)])
    lin('silkbase', [(0, '#12061F', 1), (.45, '#2A1146', 1), (.8, '#47207A', 1), (1, '#5B2D96', 1)], 0, 0, W, 0)
    lin('silksheen', [(0, '#C9AEFF', 0), (.5, '#E6D9FF', .8), (1, '#C9AEFF', 0)], 0, 300, W, 700)
    lin('rod', [(0, GOLDD, 1), (.45, GOLDL, 1), (.55, '#FFF8E0', 1), (1, GOLDD, 1)], 0, 0, 14, 14)
    lin('rimline', [(0, '#C25BFF', .2), (1, '#E7D2FF', 1)], 0, 0, W, 0)
    a('</defs>')
    a(f'<rect width="{W}" height="{H}" fill="url(#night)"/>')
    glow(640, 230, 380, 330, 'sideglow')            # the light comes from the upper right, behind the pendant
    glow(130, 900, 420, 260, 'lowglow', .8)
    # faint circuit field low on the right: thin lines, no pads, like threads in the dark
    for i in range(7):
        y = 640 + i * 34
        pts = [(W + 10, y), (560 - i * 12, y), (520 - i * 12, y + 40), (430 - i * 20, y + 40)]
        a(f'<path d="{P(pts)}" fill="none" stroke="#9C7BE0" stroke-width=".8" opacity="{.10 + .03 * (i % 3):.2f}"/>')
    # the sash: from the left edge high, sweeping down across to the right edge
    top = [(-40, 300), (230, 250), (450, 560), (W + 40, 590)]
    bot = [(-40, 520), (260, 470), (420, 760), (W + 40, 800)]
    edge = silk(top, bot, 'silkbase', 'silksheen', 'rimline')
    # two gold hairpins through the sash, crossing: tapered rods with a ball end; at the head, circuit filigree
    hairpin((110, 640), (330, 250), 9)
    hairpin((350, 650), (150, 285), 8, flip=True)
    # the pendant: a chain from the top edge to a chip at (159.7 mm, 50 mm); the verse goes under it (cover.tex)
    cx, cy = 159.7 * MM, 52 * MM
    chain((cx, -6), (cx, cy - 80), 3.6)
    a(f'<circle cx="{cx}" cy="{cy - 76}" r="7" fill="none" stroke="url(#goldline)" stroke-width="2.4"/>')   # bail
    chip(cx, cy, 86)
    for _ in range(26):                              # sparkles: crisp four-point stars, more near the light
        x, y = rnd.uniform(360, W - 20), rnd.uniform(40, 560)
        if 420 < x and 300 < y < 405: continue          # keep the verse clear (it is placed at 86-102 mm)
        if math.hypot(x - 159.7 * MM, y - 52 * MM) < 95: continue   # and the pendant
        sparkle(x, y, rnd.uniform(1.5, 4.2), '#F3E7FF', rnd.uniform(.35, .85))
    for x, y, r in [(500, 110, 7), (745, 255, 5.5), (470, 470, 4.5)]:
        sparkle(x, y, r, GOLDL, .9)
    save('ict_a_bg')

# ------------------------------------------------------------------------------------------------------------
# B. Amethyst robe: two robe panels meet in a V; the ivory collar is edged with gold circuit embroidery; a gold
#    sash with a chip brooch crosses under the V. The verse sits in the opening, the title on the robe below.
def cover_b():
    a('<defs>'); golddefs()
    lin('robeL', [(0, '#1A0B2B', 1), (.6, '#2C1347', 1), (1, '#3F1D63', 1)], 0, 0, W / 2, 0)
    lin('robeR', [(0, '#4A2472', 1), (.4, '#2E144A', 1), (1, '#16091F', 1)], W / 2, 0, W, 0)
    lin('inner', [(0, '#FBF6EC', 1), (1, '#EDE2CE', 1)], 0, 0, 0, 420)
    lin('collar', [(0, '#F4ECDD', 1), (1, '#D9CBB2', 1)], 0, 0, W, 0)
    lin('fold', [(0, '#C9A8FF', 0), (.5, '#D8C2FF', .35), (1, '#C9A8FF', 0)], 0, 0, W, 0)
    lin('sashb', [(0, '#7A5A1C', 1), (.3, '#E3C27A', 1), (.5, '#F7E5AE', 1), (.7, '#D4AF5F', 1), (1, '#7A5A1C', 1)], 0, 560, 0, 640)
    rad('vglow', [(0, '#B07BFF', .35), (1, '#6E3FD8', 0)])
    a('</defs>')
    vx, vy = W / 2, 430                                # the V point
    a(f'<rect width="{W}" height="{H}" fill="url(#inner)"/>')
    # robe panels (the opening between them shows the ivory under-robe where the verse sits)
    a(f'<path d="M0 0 H{vx - 150} Q{vx - 60} 200 {vx} {vy} L{vx} {H} H0 Z" fill="url(#robeL)"/>')
    a(f'<path d="M{W} 0 H{vx + 150} Q{vx + 60} 200 {vx} {vy} L{vx} {H} H{W} Z" fill="url(#robeR)"/>')
    for x0, op in [(90, .55), (170, .4), (250, .3), (560, .5), (640, .4), (720, .3)]:      # long soft folds of light down the robe
        a(f'<path d="M{x0 - 30} 0 Q{x0 + 10} 560 {x0 - 20} {H} L{x0 + 30} {H} Q{x0 + 50} 560 {x0 + 20} 0 Z" fill="url(#fold)" opacity="{op}"/>')
    glow(vx, vy + 160, 330, 260, 'vglow')
    # ivory collar bands along the V edges
    for s in (-1, 1):
        a(f'<path d="M{vx + s * 150} 0 Q{vx + s * 60} 200 {vx} {vy} L{vx} {vy + 48} Q{vx + s * 96} 220 {vx + s * 196} 0 Z" fill="url(#collar)"/>')
        # gold circuit embroidery along the collar: a trace following the edge, with short side branches and pads
        edge = [(vx + s * 150 + s * 22 * t, 0) for t in (0,)]
        pts = []
        for k in range(0, 21):
            t = k / 20
            x = (1 - t)**2 * (vx + s * 172) + 2 * (1 - t) * t * (vx + s * 78) + t * t * vx
            y = (1 - t)**2 * 0 + 2 * (1 - t) * t * 210 + t * t * (vy + 24)
            pts.append((x, y))
        trace(pts, w=1.8, pad=0, ends=(False, False))
        for k in (3, 7, 11, 15):
            x, y = pts[k]
            br = [(x, y), (x + s * 30, y + 30), (x + s * 62, y + 30)]
            trace(br, w=1.8, pad=4.4, ends=(False, True))
    # gold sash across, under the V, with a chip brooch at the centre
    a(f'<path d="M0 575 Q{vx} 540 {W} 575 L{W} 640 Q{vx} 605 0 640 Z" fill="url(#sashb)"/>')
    a(f'<path d="M0 578 Q{vx} 543 {W} 578" fill="none" stroke="#FFF6D6" stroke-width="1.2" opacity=".7"/>')
    chip(vx, 590, 64)
    for x in (vx - 130, vx + 130):                      # two short traces leaving the brooch along the sash
        s = 1 if x > vx else -1
        trace([(vx + s * 52, 590), (x, 590), (x + s * 22, 578)], w=1.8, pad=3.6, ends=(False, True))
    save('ict_b_bg')

# ------------------------------------------------------------------------------------------------------------
# C. Dawn silicon: the title on cream; a wave into plum dusk; a crescent drawn as concentric gold circuit arcs
#    with pads, low on the right; crisp outlined sparkles in the dusk (no blurred dots: this cover is light on top).
def cover_c():
    rnd = random.Random(5)
    a('<defs>'); golddefs()
    lin('cream', [(0, '#FBF5EA', 1), (1, '#F2E6D2', 1)], 0, 0, 0, 520)
    lin('dusk', [(0, '#5A2A6E', 1), (.45, '#331747', 1), (1, '#170A22', 1)], 0, 480, 0, H)
    rad('cglow', [(0, '#E7B8FF', .45), (.5, '#A66BE0', .18), (1, '#6E3FD8', 0)])
    lin('waveline', [(0, GOLDD, 0), (.2, GOLD, 1), (.8, GOLDL, 1), (1, GOLDD, 0)], 0, 0, W, 0)
    a('</defs>')
    a(f'<rect width="{W}" height="{H}" fill="url(#cream)"/>')
    wave = f'M0 520 C 200 470, 360 600, 560 540 S {W - 60} 470, {W} 500 L{W} {H} L0 {H} Z'
    a(f'<path d="{wave}" fill="url(#dusk)"/>')
    a(f'<path d="M0 520 C 200 470, 360 600, 560 540 S {W - 60} 470, {W} 500" fill="none" stroke="url(#waveline)" stroke-width="2.2"/>')
    cx, cy, R = 560, 770, 150
    glow(cx, cy, 260, 240, 'cglow')
    a('<defs><mask id="moon"><rect width="100%" height="100%" fill="black"/>'
      f'<circle cx="{cx}" cy="{cy}" r="{R - 8}" fill="white"/><circle cx="{cx + 62}" cy="{cy - 40}" r="{R - 18}" fill="black"/></mask>'
      '<radialGradient id="moonfill" cx=".35" cy=".6" r=".7"><stop offset="0" stop-color="#FFF4DA"/><stop offset=".6" stop-color="#F0D9A0"/>'
      '<stop offset="1" stop-color="#C9A35A"/></radialGradient></defs>')
    a(f'<rect width="{W}" height="{H}" fill="url(#moonfill)" mask="url(#moon)" opacity=".95"/>')
    # the crescent: arcs of a circle from 200 to 340 degrees ... drawn as traces of decreasing radius, each ending in pads,
    # the inner edge cut by a second circle (the dark part of the moon)
    for i, r in enumerate([R + 4, R + 18, R + 32]):
        a0, a1 = math.radians(95 + i * 14), math.radians(255 - i * 14)
        n = 40
        pts = [(cx + r * math.cos(a0 + (a1 - a0) * k / n), cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
        trace(pts, w=2.1 - i * .25, pad=4.4 - i * .5, glowc='#FFD98A')
    # short branches off the outer arc, like traces leaving a bus
    for ang in (125, 175, 225):
        t = math.radians(ang); x, y = cx + (R + 32) * math.cos(t), cy + (R + 32) * math.sin(t)
        x2, y2 = cx + (R + 58) * math.cos(t), cy + (R + 58) * math.sin(t)
        trace([(x, y), (x2, y2), (x2 - 22, y2)], w=1.6, pad=3.6, ends=(False, True))
    for _ in range(30):
        x, y = rnd.uniform(30, W - 30), rnd.uniform(600, 1000)
        if math.hypot(x - cx, y - cy) < R + 40: continue
        sparkle(x, y, rnd.uniform(2, 5), '#F3E7FF', rnd.uniform(.35, .8), outline=rnd.random() < .5)
    for x, y, r in [(120, 640, 6), (330, 900, 5), (720, 620, 5)]:
        sparkle(x, y, r, GOLDL, .9)
    save('ict_c_bg')

if __name__ == '__main__':
    pick = sys.argv[1:] or ['A', 'B', 'C']
    for k in pick: {'A': cover_a, 'B': cover_b, 'C': cover_c}[k.upper()]()
