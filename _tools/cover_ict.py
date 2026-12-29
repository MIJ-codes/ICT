# ICT book covers, version 2 (2026-12-25). Miad: the first three (night sash with hairpins, amethyst robe, dawn moon)
# were the Physics covers in other colours; ICT needs its own, with an ICT vibe that still follows his taste.
# His taste (the Physics covers he chose and the rules learnt there, Physics _portable/covers/README.md): deep colour
# and gold, richness from light and not from printed patterns, one clear shape, crisp shapes (no blurred dots) on a
# light cover. The ICT vibe comes from ICT itself, not from jewellery:
#   fibre  - optical fibres sweep in and open into a spray of glowing tips (light carrying data; dark)
#   die    - one large gold microchip, its circuit traces radiating out and fading into the dark (dark, symmetric)
#   globe  - a fine gold globe of a network: nodes, links arcing between them, a satellite ring (light top)
# Run from the top folder (ICT/Notes/):  python _tools/cover_ict.py [fibre die globe]
#   -> Figures/cover/ict_{fibre,die,globe}_bg.{svg,pdf,png}; the texts are placed in style/cover_ict.tex.
# Version 1 (script and art): Archive/ICT covers v1 (2026-12-25, Physics compositions)/.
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
    a(f'<linearGradient id="{id_}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" gradientUnits="userSpaceOnUse">' +
      ''.join(f'<stop offset="{p}" stop-color="{c}" stop-opacity="{op}"/>' for p, c, op in stops) + '</linearGradient>')
def rad(id_, stops, cx=.5, cy=.5, r=.5):
    a(f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">' +
      ''.join(f'<stop offset="{p}" stop-color="{c}" stop-opacity="{op}"/>' for p, c, op in stops) + '</radialGradient>')
def glow(x, y, rx, ry, g, op=1): a(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="url(#{g})" opacity="{op}"/>')

def bez(p, t):
    u = 1 - t
    return tuple(u**3 * p[0][i] + 3 * u * u * t * p[1][i] + 3 * u * t * t * p[2][i] + t**3 * p[3][i] for i in (0, 1))
def lerp(p, q, s): return (p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * s)

def sparkle(x, y, r, c='#FFFFFF', op=.9, outline=False):
    q = r * .22
    d = f'M{x:.1f} {y - r:.1f} Q{x + q:.1f} {y - q:.1f} {x + r:.1f} {y:.1f} Q{x + q:.1f} {y + q:.1f} {x:.1f} {y + r:.1f} Q{x - q:.1f} {y + q:.1f} {x - r:.1f} {y:.1f} Q{x - q:.1f} {y - q:.1f} {x:.1f} {y - r:.1f} Z'
    a(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.1" opacity="{op}"/>' if outline else f'<path d="{d}" fill="{c}" opacity="{op}"/>')

def pin(x, y, r, halo=True):
    """A gold pad: a small sphere at a trace end."""
    if halo: a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 1.9:.1f}" fill="url(#padglow)"/>')
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#sphere)" stroke="{GOLDD}" stroke-width=".8"/>')
    a(f'<circle cx="{x - r * .32:.1f}" cy="{y - r * .36:.1f}" r="{r * .3:.1f}" fill="#FFFBEA" opacity=".85"/>')

def trace(pts, w=2.4, pad=4.6, glowc=None, grad='goldline', ends=(True, True), op=1):
    """A gold circuit trace: a polyline with 45-degree bends, round pads at its ends, a soft glow under it."""
    d = P(pts)
    a(f'<g opacity="{op:.2f}">')
    if glowc:
        for gw, gop in [(14, .06), (7, .12)]:
            a(f'<path d="{d}" fill="none" stroke="{glowc}" stroke-width="{gw}" opacity="{gop}" stroke-linejoin="round" stroke-linecap="round"/>')
    a(f'<path d="{d}" fill="none" stroke="{GOLDD}" stroke-width="{w + 1.2:.1f}" stroke-linejoin="round" stroke-linecap="round" opacity=".7"/>')
    a(f'<path d="{d}" fill="none" stroke="url(#{grad})" stroke-width="{w:.1f}" stroke-linejoin="round" stroke-linecap="round"/>')
    for (x, y), on in zip((pts[0], pts[-1]), ends):
        if on and pad: pin(x, y, pad)
    a('</g>')

def chip(cx, cy, s, body='#1B0F2C', die='chipdie', legs=5):
    """A chip in gold: a dark enamel body in a gold bezel, gold legs on four sides, a lit gold die."""
    a(f'<g transform="translate({cx:.1f} {cy:.1f})">')
    # its own gold: a gradient in the chip's coordinates (the page's runs from the page corner: the legs came out brown)
    lin('goldchip', [(0, GOLDD, 1), (.3, GOLDL, 1), (.55, GOLD, 1), (.8, '#F0D592', 1), (1, GOLDD, 1)], -s * .8, -s * .8, s * .8, s * .8)
    a(f'<rect x="{-s * .9:.1f}" y="{-s * .9:.1f}" width="{s * 1.8:.1f}" height="{s * 1.8:.1f}" rx="{s * .25:.1f}" fill="url(#padglow)" opacity=".9"/>')
    L = s * .22
    for side in range(4):
        a(f'<g transform="rotate({90 * side})">')
        for k in range(legs):
            x = -s * .42 + k * s * .84 / (legs - 1)
            a(f'<rect x="{x - s * .035:.1f}" y="{-s * .5 - L:.1f}" width="{s * .07:.1f}" height="{L:.1f}" rx="{s * .02:.1f}" fill="url(#goldchip)" stroke="{GOLDD}" stroke-width=".4"/>')
        a('</g>')
    a(f'<rect x="{-s / 2:.1f}" y="{-s / 2:.1f}" width="{s:.1f}" height="{s:.1f}" rx="{s * .1:.1f}" fill="url(#goldchip)" stroke="{GOLDD}" stroke-width="1"/>')
    a(f'<rect x="{-s * .43:.1f}" y="{-s * .43:.1f}" width="{s * .86:.1f}" height="{s * .86:.1f}" rx="{s * .07:.1f}" fill="{body}"/>')
    a(f'<rect x="{-s * .24:.1f}" y="{-s * .24:.1f}" width="{s * .48:.1f}" height="{s * .48:.1f}" rx="{s * .04:.1f}" fill="url(#{die})" stroke="{GOLDL}" stroke-width=".8"/>')
    # the die's own fine wiring: a grid of engraved lines
    for k in range(5):
        t = -s * .18 + k * s * .09
        a(f'<path d="M{-s * .19:.1f} {t:.1f} H{s * .19:.1f} M{t:.1f} {-s * .19:.1f} V{s * .19:.1f}" stroke="{GOLDD}" stroke-width=".6" opacity=".35"/>')
    # bond wires: from the die's edge to the bezel, one per leg
    for side in range(4):
        a(f'<g transform="rotate({90 * side})">')
        for k in range(legs):
            x = -s * .42 + k * s * .84 / (legs - 1)
            xd = x * .5
            a(f'<path d="M{xd:.1f} {-s * .24:.1f} Q{(x + xd) / 2:.1f} {-s * .40:.1f} {x * .92:.1f} {-s * .43:.1f}" fill="none" stroke="{GOLDL}" stroke-width=".7" opacity=".8"/>')
        a('</g>')
    a(f'<path d="M{-s * .43:.1f} {-s * .43:.1f} L{s * .43:.1f} {-s * .43:.1f}" stroke="#FFFFFF" stroke-width="1" opacity=".25"/>')
    a(f'<circle cx="{-s * .34:.1f}" cy="{-s * .34:.1f}" r="{s * .03:.1f}" fill="{GOLDL}" opacity=".8"/>')   # pin-1 mark
    a('</g>')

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
# 1. Fibre light. A night lit from the right. A bundle of optical fibres comes in from the left edge low down,
#    runs right and rises, then opens into a fountain of fibres whose tips glow (violet, a few gold). Small pulses
#    of light travel along some fibres. Verse at the top, title on the left above the spray, footer clear below.
def cover_fibre():
    rnd = random.Random(7)
    a('<defs>'); golddefs()
    lin('night', [(0, '#140A28', 1), (.55, '#0C0619', 1), (1, '#05030B', 1)], 0, 0, 0, H)
    rad('sideglow', [(0, '#8F5BFF', .42), (.45, '#6E3FD8', .16), (1, '#3A1E7A', 0)])
    rad('heart', [(0, '#FFE2A0', .55), (.35, '#E0A8FF', .22), (1, '#8F5BFF', 0)])
    rad('tipv', [(0, '#FFFFFF', 1), (.18, '#F1E6FF', .9), (.45, '#B48BFF', .35), (1, '#8F5BFF', 0)])
    rad('tipg', [(0, '#FFFFFF', 1), (.18, '#FFF1C8', .9), (.45, '#F2C66A', .38), (1, '#D4AF5F', 0)])
    rad('pulse', [(0, '#FFFFFF', .95), (.4, '#E9DCFF', .5), (1, '#B48BFF', 0)])
    a('</defs>')
    a(f'<rect width="{W}" height="{H}" fill="url(#night)"/>')
    pv = (575, 790)                                   # where the bundle opens
    glow(620, 560, 420, 380, 'sideglow')
    glow(pv[0], pv[1], 120, 90, 'heart', .9)
    N = 54
    fib = []
    for i in range(N):
        u = i / (N - 1)                               # 0 = top of the bundle ... 1 = bottom
        off = (u - .5) * 46
        th = math.radians(-150 + 128 * u + rnd.uniform(-4, 4))     # the fountain: tips from up-left to up-right
        R = rnd.uniform(230, 430) * (1 - .25 * abs(u - .45))
        tip = (pv[0] + R * math.cos(th), pv[1] + R * math.sin(th) * 1.05)
        p0 = (-30, 905 + off)
        p1 = (250, 905 + off * .8)
        p2 = (pv[0] - 40 + off * .25, pv[1] + 40 + off * .35)
        mid = (pv[0] + 30 * math.cos(th), pv[1] + 30 * math.sin(th))   # leave the bundle along the spray direction
        seg1 = [p0, p1, p2, mid]
        c1 = (mid[0] + (mid[0] - p2[0]) * .9, mid[1] + (mid[1] - p2[1]) * .9)
        seg2 = [mid, c1, (tip[0] - R * .25 * math.cos(th), tip[1] - R * .45 * math.sin(th) + R * .06), tip]
        gold = i % 7 == 3
        fib.append((seg1, seg2, tip, gold, u))
    r2 = random.Random(99)                            # the additions (2026-12-25, Miad: "a bit more"): own random numbers
    # a faint burst of light behind the spray
    for k in range(26):
        th = math.radians(-168 + 156 * k / 25 + r2.uniform(-2, 2)); L = r2.uniform(300, 520)
        x2, y2 = pv[0] + L * math.cos(th), pv[1] + L * math.sin(th)
        a(f'<defs><linearGradient id="ray{k}" x1="{pv[0]}" y1="{pv[1]}" x2="{x2:.1f}" y2="{y2:.1f}" gradientUnits="userSpaceOnUse">'
          f'<stop offset="0" stop-color="#E9DCFF" stop-opacity="{r2.uniform(.16, .28):.2f}"/><stop offset="1" stop-color="#B48BFF" stop-opacity="0"/></linearGradient></defs>')
        a(f'<path d="M{pv[0]} {pv[1]} L{x2:.1f} {y2:.1f}" stroke="url(#ray{k})" stroke-width="{r2.uniform(1.5, 5):.1f}"/>')
    # a slim gold bundle from the right edge, meeting the main one where it opens: two streams joining
    for k in range(17):
        off = (k - 8) * 3.4
        q = [(W + 30, 905 + off), (690, 905 + off * .95), (650 + off * .5, 830 + off * .55), (pv[0] + 18 + off * .15, pv[1] + 10 + off * .25)]
        pts = [bez(q, t / 40) for t in range(41)]
        a(f'<defs><linearGradient id="gb{k}" x1="{W}" y1="905" x2="{pv[0]}" y2="{pv[1]}" gradientUnits="userSpaceOnUse">'
          f'<stop offset="0" stop-color="#7A5A22" stop-opacity=".55"/><stop offset="1" stop-color="{GOLDL}" stop-opacity=".9"/></linearGradient></defs>')
        a(f'<path d="{P(pts)}" fill="none" stroke="url(#gb{k})" stroke-width="{r2.uniform(.9, 1.4):.2f}" stroke-linecap="round"/>')
    gs = [bez([(W + 30, 905), (690, 905), (650, 830), (pv[0] + 18, pv[1] + 10)], t / 30) for t in range(31)]
    for w, op in [(56, .04), (34, .06), (18, .08)]:
        a(f'<path d="{P(gs)}" fill="none" stroke="#F2C66A" stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>')
    # the bundle's sheath: a soft light under the tight part
    sheath = [bez([(-30, 905), (250, 905), (pv[0] - 40, pv[1] + 40), pv], k / 40) for k in range(41)]
    for w, op in [(70, .05), (44, .08), (26, .10)]:
        a(f'<path d="{P(sheath)}" fill="none" stroke="#9C74FF" stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>')
    for k, (s1, s2, tip, gold, u) in enumerate(fib):
        pts = [bez(s1, t / 40) for t in range(41)] + [bez(s2, t / 40) for t in range(1, 41)]
        g = f'f{k}'
        c0, c1 = ('#6B4B1E', GOLDL) if gold else ('#2E1B5E', '#E4D6FF')
        a(f'<defs><linearGradient id="{g}" x1="0" y1="905" x2="{tip[0]:.1f}" y2="{tip[1]:.1f}" gradientUnits="userSpaceOnUse">'
          f'<stop offset="0" stop-color="{c0}" stop-opacity=".55"/><stop offset=".55" stop-color="{c1}" stop-opacity=".55"/>'
          f'<stop offset="1" stop-color="{c1}" stop-opacity=".95"/></linearGradient></defs>')
        a(f'<path d="{P(pts)}" fill="none" stroke="url(#{g})" stroke-width="{1.5 if gold else rnd.uniform(.9, 1.4):.2f}" stroke-linecap="round"/>')
        if k % 5 == 1:                                # a pulse of light on its way out, a short trail behind it
            j = rnd.randint(45, 70); x, y = pts[j]
            for m in range(1, 9):
                a(f'<path d="{P(pts[j - m:j - m + 2])}" stroke="#FFFFFF" stroke-width="{2.4 - m * .22:.2f}" opacity="{.75 - m * .085:.2f}" stroke-linecap="round"/>')
            glow(x, y, 7, 7, 'pulse', .9)
    for s1, s2, tip, gold, u in fib:                  # the tips, over the fibres
        r = rnd.uniform(7, 13) * (1.25 if gold else 1)
        glow(tip[0], tip[1], r, r, 'tipg' if gold else 'tipv')
        a(f'<circle cx="{tip[0]:.1f}" cy="{tip[1]:.1f}" r="1.6" fill="#FFFFFF"/>')
    for s1, s2, tip, gold, u in fib[2::9]:            # glints on a few tips
        sparkle(tip[0], tip[1], 10, GOLDL if gold else '#FFFFFF', .9)
    for _ in range(34):                               # crisp stars in the dark, away from the texts
        x, y = rnd.uniform(20, W - 20), rnd.uniform(30, 1000)
        if y < 140 and 230 < x < 570: continue        # the verse
        if 160 < y < 390 and x < 660: continue        # the title
        if 860 < y and x < 700: continue              # the bundle
        sparkle(x, y, rnd.uniform(1.4, 3.6), '#F3E7FF', rnd.uniform(.3, .75))
    save('ict_fibre_bg')

# ------------------------------------------------------------------------------------------------------------
# 2. Golden die. Deep plum night, a warm light behind one large gold chip high in the middle. From every leg a
#    gold trace runs out, bends at 45 degrees and ends in a pad; the traces fade into the dark with distance.
#    Verse at the top, the title centred below the chip.
def cover_die():
    rnd = random.Random(3)
    cx, cy, s = W / 2, 400, 150
    a('<defs>'); golddefs()
    lin('night', [(0, '#1A0B2A', 1), (.5, '#100720', 1), (1, '#06030C', 1)], 0, 0, 0, H)
    rad('warm', [(0, '#FFD98A', .38), (.3, '#C08BFF', .18), (1, '#6E3FD8', 0)])
    rad('fade', [(0, '#FFFFFF', 1), (.45, '#FFFFFF', .9), (.9, '#FFFFFF', 0)])
    rad('pulse', [(0, '#FFFFFF', .95), (.35, '#FFE7A8', .6), (1, '#FFD98A', 0)])
    a(f'<mask id="far" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
      f'<ellipse cx="{cx}" cy="{cy}" rx="440" ry="400" fill="url(#fade)"/></mask>')
    a('</defs>')
    a(f'<rect width="{W}" height="{H}" fill="url(#night)"/>')
    glow(cx, cy, 380, 340, 'warm')
    # faint second layer: thin straight lines of a board far behind, to give depth
    a('<g mask="url(#far)" opacity=".22">')
    for k in range(-9, 10):
        x = cx + k * 38
        a(f'<path d="M{x:.0f} {cy - 360} V{cy + 330}" stroke="#9C7BE0" stroke-width=".6"/>')
    for k in range(-9, 9):
        y = cy + k * 38
        a(f'<path d="M{cx - 380} {y:.0f} H{cx + 380}" stroke="#9C7BE0" stroke-width=".6"/>')
    a('</g>')
    # the traces: from each leg straight out, a 45-degree bend away from the middle of the side, straight on
    legs = 5
    a('<g mask="url(#far)">')
    for side in range(4):
        ang = math.radians(90 * side)
        cs, sn = math.cos(ang), math.sin(ang)
        def rot(x, y): return (cx + x * cs - y * sn, cy + x * sn + y * cs)
        for k in range(legs):
            x = -s * .42 + k * s * .84 / (legs - 1)
            sgn = 0 if abs(x) < 1 else (1 if x > 0 else -1)
            y0 = -s * .5 - s * .22
            L1 = 24 + abs(k - 2) * 14
            d = 40 + rnd.uniform(0, 50) if sgn else 0
            L3 = rnd.uniform(70, 150) + (50 if sgn == 0 else 0)
            if side == 2: L3 *= .6                    # down: leave room for the title
            if side == 0:                             # up: keep the verse clear, turn the outer ones sideways
                L3 *= .55
            pts = [(x, y0), (x, y0 - L1), (x + sgn * d, y0 - L1 - d), (x + sgn * d, y0 - L1 - d - L3)]
            if side == 0 and sgn:
                q = pts[-1]; pts.append((q[0] + sgn * 90, q[1] - 0)); pts[-1] = (q[0] + sgn * rnd.uniform(70, 140), q[1])
            tp = [rot(*p) for p in pts]
            trace(tp, w=2.2, pad=4.4, ends=(False, True))
            if (side + k) % 3 == 0:                   # a signal on its way out
                x, y = lerp(tp[-2], tp[-1], rnd.uniform(.3, .7)); glow(x, y, 9, 9, 'pulse')
            if sgn and k in (0, 4):                   # a branch off the outer traces
                bx, by = pts[2]
                br = [(bx, by), (bx + sgn * 34, by - 34), (bx + sgn * 34, by - 34 - rnd.uniform(40, 90))]
                trace([rot(*p) for p in br], w=1.5, pad=3.4, ends=(False, True))
    a('</g>')
    chip(cx, cy, s)
    for _ in range(40):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(30, 1000)
        if math.hypot(x - cx, y - cy) < 330: continue
        if y < 140 and 230 < x < 570: continue
        if 680 < y < 900 and 100 < x < 700: continue  # the title
        sparkle(x, y, rnd.uniform(1.3, 3.4), '#F3E7FF', rnd.uniform(.3, .7))
    for x, y, r in [(110, 200, 5), (690, 760, 5.5), (80, 640, 4)]:
        sparkle(x, y, r, GOLDL, .85)
    save('ict_die_bg')

# ------------------------------------------------------------------------------------------------------------
# 3. Network globe. Warm ivory, deepening low down into wine (the footer stays on dark). A globe of fine gold
#    meridians and parallels, tilted; nodes on it, links arcing above the surface between them, a satellite on a
#    thin ring. Crisp lines and dots on the light part (no blurred dots: they print like stains).
def cover_globe():
    rnd = random.Random(21)
    cx, cy, R = 545, 690, 285
    a('<defs>'); golddefs()
    lin('paper', [(0, '#FCF7EE', 1), (.55, '#F5EADB', 1), (.74, '#EAD3C3', 1), (.86, '#8E3B55', 1), (1, '#3E1530', 1)], 0, 0, 0, H)
    rad('sea', [(0, '#FFFFFF', .7), (.7, '#F6E7D2', .35), (1, '#E8CFAE', .1)], .38, .32, .75)
    a(f'<mask id="outside" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="white"/>'
      f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="black"/></mask>')
    a('</defs>')
    a(f'<rect width="{W}" height="{H}" fill="url(#paper)"/>')
    SP, TI, RO = math.radians(30), math.radians(22), math.radians(-16)   # spin, tilt toward the viewer, roll
    def vec(lat, lon): return (math.cos(lat) * math.sin(lon), math.sin(lat), math.cos(lat) * math.cos(lon))
    def view(p):                                      # globe coordinates -> view (x right, y up, z toward the viewer)
        x, y, z = p
        x, z = x * math.cos(SP) + z * math.sin(SP), -x * math.sin(SP) + z * math.cos(SP)
        y, z = y * math.cos(TI) - z * math.sin(TI), y * math.sin(TI) + z * math.cos(TI)
        x, y = x * math.cos(RO) - y * math.sin(RO), x * math.sin(RO) + y * math.cos(RO)
        return x, y, z
    def scr(q, h=1): return cx + R * h * q[0], cy - R * h * q[1]
    # the ring's back half first, only outside the globe (the globe hides the rest)
    rx, ry, rot = R * 1.34, R * .30, -16
    def ring(t):
        x, y = rx * math.cos(t), ry * math.sin(t)
        c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        return cx + x * c - y * s_, cy + x * s_ + y * c
    a(f'<path d="{P([ring(math.radians(t)) for t in range(180, 361, 2)])}" fill="none" stroke="{GOLD}" stroke-width="1.2" opacity=".55" mask="url(#outside)"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#sea)"/>')
    def line(ps3, w):
        seg, cur = [], None
        for q in ps3:
            f = q[2] >= 0
            if cur is None or f != cur[0]:
                if cur: seg.append(cur)
                cur = (f, [scr(q)])
            else: cur[1].append(scr(q))
        seg.append(cur)
        for f, ps in seg:
            if len(ps) > 1:
                a(f'<path d="{P(ps)}" fill="none" stroke="{"#A47E32" if f else "#D8C29C"}" stroke-width="{w if f else w * .7:.2f}" opacity="{.95 if f else .5}"/>')
    for k in range(12):                               # meridians, pole to pole
        lon = math.radians(k * 30)
        line([view(vec(math.radians(t), lon)) for t in range(-90, 91, 2)], 1.0)
    for lat in range(-75, 90, 15):                    # parallels
        line([view(vec(math.radians(lat), math.radians(t))) for t in range(0, 361, 2)], 1.3 if lat == 0 else .9)
    a(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{GOLDD}" stroke-width="1.6"/>')
    # nodes: spread over the front (a minimum distance apart)
    nodes = []
    while len(nodes) < 15:
        q = vec(math.radians(rnd.uniform(-70, 75)), math.radians(rnd.uniform(-180, 180)))
        vq = view(q)
        if vq[2] < .3: continue
        if any(sum((m - n) ** 2 for m, n in zip(q, r_)) < .16 for r_ in nodes): continue
        nodes.append(q)
    def arc(p, q, lift=.12):                          # a link: the great circle from p to q, lifted above the surface
        om = math.acos(max(-1, min(1, sum(i * j for i, j in zip(p, q)))))
        out = []
        for k in range(41):
            t = k / 40
            a1, b1 = math.sin((1 - t) * om) / math.sin(om), math.sin(t * om) / math.sin(om)
            m = tuple(a1 * p[i] + b1 * q[i] for i in range(3))
            out.append(scr(view(m), 1 + lift * om * math.sin(math.pi * t)))
        return out
    pairs = set()
    for i in range(len(nodes)):                       # each node to its two nearest
        d = sorted(range(len(nodes)), key=lambda j: sum((m - n) ** 2 for m, n in zip(nodes[i], nodes[j])))
        for j in d[1:3]: pairs.add(tuple(sorted((i, j))))
    for i, j in sorted(pairs):
        pts = arc(nodes[i], nodes[j])
        a(f'<path d="{P(pts)}" fill="none" stroke="#7A2E52" stroke-width="1.5" opacity=".85" stroke-linecap="round"/>')
        if (i + j) % 3 == 0:                          # a packet on its way
            x, y = pts[rnd.randint(14, 26)]
            a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="#7A2E52"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5.2" fill="none" stroke="#7A2E52" stroke-width=".8" opacity=".55"/>')
    for q in nodes:
        x, y = scr(view(q))
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="none" stroke="{GOLDD}" stroke-width=".9" opacity=".7"/>')
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="url(#sphere)" stroke="#5A2A3E" stroke-width=".9"/>')
    # the ring's front half, over the globe, with a satellite on it sending to the globe
    a(f'<path d="{P([ring(math.radians(t)) for t in range(0, 181, 2)])}" fill="none" stroke="url(#goldline)" stroke-width="1.9"/>')
    sx, sy = ring(math.radians(150))
    a(f'<g transform="translate({sx:.1f} {sy:.1f}) rotate(-16)">'
      f'<rect x="-25" y="-4.5" width="15" height="9" fill="#F2E3C0" stroke="{GOLDD}" stroke-width=".9"/>'
      f'<rect x="10" y="-4.5" width="15" height="9" fill="#F2E3C0" stroke="{GOLDD}" stroke-width=".9"/>'
      f'<path d="M-17.5 -4.5 V4.5 M17.5 -4.5 V4.5" stroke="{GOLDD}" stroke-width=".6"/>'
      f'<rect x="-9" y="-7" width="18" height="14" rx="2" fill="url(#sphere)" stroke="{GOLDD}" stroke-width=".9"/></g>')
    ang = math.degrees(math.atan2(cy - sy, cx - sx))  # its signal: three arcs facing the globe
    for k in range(3):
        r = 14 + k * 8
        a(f'<path d="M{sx + r * math.cos(math.radians(ang - 35)):.1f} {sy + r * math.sin(math.radians(ang - 35)):.1f} '
          f'A{r} {r} 0 0 1 {sx + r * math.cos(math.radians(ang + 35)):.1f} {sy + r * math.sin(math.radians(ang + 35)):.1f}" '
          f'fill="none" stroke="#7A2E52" stroke-width="1.1" opacity="{.85 - k * .22:.2f}"/>')
    for _ in range(16):                               # crisp outlined stars in the wine at the foot
        x, y = rnd.uniform(30, W - 30), rnd.uniform(990, 1100)
        if x < 330 or x > 540: continue               # the footer texts
        sparkle(x, y, rnd.uniform(2, 4), '#F6E3D0', rnd.uniform(.4, .8), outline=True)
    save('ict_globe_bg')

# ------------------------------------------------------------------------------------------------------------
# The verse (Miad, 2026-12-25: not Ta Ha 20:46, the Physics verse). Al-Alaq 96:4-5, "Who taught by the pen, taught
# man that which he knew not" (Saheeh International): knowledge passed on through a medium. The Arabic is the
# Uthmani text from api.quran.com (verse_key 96:4 and 96:5), each ayah closed by a ring with its number.
# Set in Chrome (Arabic letters must be joined by a browser), printed to PDF and cropped to the ink.
VERSE = ['\u0671\u0644\u0651\u064e\u0630\u0650\u0649 \u0639\u064e\u0644\u0651\u064e\u0645\u064e \u0628\u0650\u0671\u0644\u0652\u0642\u064e\u0644\u064e\u0645\u0650',
         '\u0639\u064e\u0644\u0651\u064e\u0645\u064e \u0671\u0644\u0652\u0625\u0650\u0646\u0633\u064e\u0640\u0670\u0646\u064e \u0645\u064e\u0627 \u0644\u064e\u0645\u0652 \u064a\u064e\u0639\u0652\u0644\u064e\u0645\u0652']
def verse(colour='#E8CF8E', name='cover_verse_alaq_gold'):
    mark = lambda n: f'<span class="m">{n}</span>'
    html = ('<meta charset="utf-8"><style>@page{size:1400px 300px;margin:0}body{margin:0}'
            f'div{{direction:rtl;font-family:Arial;font-size:56px;color:{colour};white-space:nowrap;padding:60px;line-height:1.6}}'
            f'.m{{display:inline-block;font-size:24px;width:40px;height:40px;line-height:40px;text-align:center;'
            f'border:1.6px solid {colour};border-radius:50%;margin:0 14px;vertical-align:middle;position:relative;top:-4px}}</style>'
            f'<div>{VERSE[0]} {mark(chr(0x664))} {VERSE[1]} {mark(chr(0x665))}</div>')
    open(TMP + 'v.html', 'w', encoding='utf-8').write(html)
    f = os.path.join(OUT, name + '.pdf')
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer', '--user-data-dir=' + TMP + 'chrome',
                    '--print-to-pdf=' + f + '.tmp.pdf', 'file:///' + TMP + 'v.html'], capture_output=True, timeout=120)
    import pymupdf
    d = pymupdf.open(f + '.tmp.pdf'); pg = d[0]
    r = pymupdf.Rect()
    for b in pg.get_bboxlog(): r |= pymupdf.Rect(b[1])
    r = r + (-1, -1, 1, 1)
    out = pymupdf.open(); np_ = out.new_page(width=r.width, height=r.height)
    np_.show_pdf_page(np_.rect, d, 0, clip=r)
    out.save(f); out.close(); d.close(); os.remove(f + '.tmp.pdf')
    pymupdf.open(f)[0].get_pixmap(dpi=200).save(os.path.join(TMP, name + '.png'))
    print(name, f'{r.width:.0f} x {r.height:.0f} pt')

COVERS = {'verse': verse, 'fibre': cover_fibre, 'die': cover_die, 'globe': cover_globe}
if __name__ == '__main__':
    for k in sys.argv[1:] or list(COVERS): COVERS[k]()
