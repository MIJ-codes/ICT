# Figures of Chapter 4 (Web Design and HTML). Run: python _tools/ch4_figs.py [name ...]
# One function per figure; each saves Figures/ch4/NN_name.svg/.pdf/.png. Look at the PNG after a change.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from figlib import *
from icons import *

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def TT(x, y, s, z=19, c=IN, a='middle', b='bold'):
    o.append(f'<text x="{x}" y="{y}" font-family="Consolas, DejaVu Sans Mono, monospace" font-size="{z}" '
             f'font-weight="{b}" fill="{c}" text-anchor="{a}" xml:space="preserve">{esc(s)}</text>')
def Tn(x, y, s, z=17, c=IN, a='middle'): T(x, y, esc(s), z, c, a, 'normal')
def Tb(x, y, s, z=19, c=IN, a='middle'): T(x, y, esc(s), z, c, a, 'bold')
def brace(x1, x2, y, c, up=False):
    d = -10 if up else 10; m = (x1 + x2) / 2
    P([(x1, y), (x1, y + d), (m - 8, y + d), (m, y + 2 * d), (m + 8, y + d), (x2, y + d), (x2, y)], c, 2.4)
def node(x, y, w, h, f, s, txt, z=17, mono=False):
    card(x - w / 2, y - h / 2, w, h, f, s, 10)
    (TT if mono else Tb)(x, y + z * .35, txt, z, s if s != LG else IN)
def line(x1, y1, x2, y2, c=LG, w=2.6): P([(x1, y1), (x2, y2)], c, w)

def internet_www():
    W, H = 900, 380
    Tb(450, 34, 'Services that RUN ON the Internet', 19, IN)
    svc = [('WWW', 'web pages', OR, LO, lambda x, y: monitor(x, y, .62, OR)),
           ('Email', 'messages', GR, LGn, lambda x, y: envelope(x, y, .6, GR)),
           ('FTP', 'files', PU, LP, lambda x, y: folder(x, y, .58, PU)),
           ('VoIP', 'voice calls', RD, LR, lambda x, y: mobile(x, y, .6, RD))]
    for i, (a, b, c, f, icon) in enumerate(svc):
        x = 140 + i * 207
        card(x - 88, 52, 176, 140, f, c); icon(x, 98, ); Tb(x, 160, a, 20, c); Tn(x, 181, b, 15, c)
        AR(x, 196, x, 238, c, 4, 12)
    card(40, 244, 820, 110, LB_, BL)
    globe(118, 299, .78, BL, 'white')
    Tb(500, 290, 'INTERNET: the network of networks', 22, BL)
    Tn(500, 320, 'cables, routers, computers and phones joined all over the world', 16, BL)
    save('ch4/01_internet_www', W, H)

def web_works():
    W, H = 900, 420
    laptop(140, 232, 1.25, OR); Tb(140, 318, 'Browser (client)', 18, OR); TT(140, 342, 'www.abc.com', 15, OR)
    server(450, 72, .78, PU); Tb(510, 62, 'DNS server', 19, PU, 'start'); TT(510, 88, 'www.abc.com → 1.2.3.4', 14, PU, 'start')
    server(760, 232, 1.05, BL); Tb(760, 318, 'Web server', 18, BL); TT(760, 342, '1.2.3.4', 15, BL)
    doc(852, 250, .5, BL, 'HTML')
    AR(120, 178, 400, 62, PU, 4, 12); N(205, 116, '1', PU); Tn(185, 150, 'IP of www.abc.com?', 15, PU, 'end')
    AR(418, 108, 186, 196, PU, 4, 12); N(320, 170, '2', PU); Tn(342, 196, '1.2.3.4', 15, PU, 'start')
    AR(225, 222, 695, 222, OR, 4, 12); N(450, 198, '3', OR); Tn(450, 248, 'HTTP request: send index.html', 16, OR)
    AR(695, 282, 225, 282, BL, 4, 12); N(450, 306, '4', BL); Tn(450, 336, 'HTTP response: the HTML file', 16, BL)
    N(300, 388, '5', GR); Tb(322, 394, 'the browser draws the page', 17, GR, 'start')
    save('ch4/02_web_works', W, H)

def static_dynamic():
    W, H = 900, 430
    Tb(30, 34, 'Static website', 21, OR, 'start')
    laptop(120, 110, .8, OR); Tn(120, 165, 'Browser', 15, OR)
    server(450, 108, .75, BL); Tn(450, 165, 'Web server', 15, BL)
    AR(185, 98, 400, 98, IN, 3.4, 11); AR(400, 122, 185, 122, IN, 3.4, 11)
    doc(690, 108, .7, OR, 'HTML'); Tn(690, 165, 'page.html (ready-made)', 15, IN)
    dash([(500, 108), (650, 108)], LG, 2.4)
    Tn(450, 196, 'Every visitor gets the same stored file. Fast, no database.', 16, IN)
    Tb(30, 248, 'Dynamic website', 21, GR, 'start')
    laptop(120, 322, .8, OR); Tn(120, 377, 'Browser', 15, OR)
    server(450, 320, .75, GR); Tn(450, 377, 'Web server + PHP / ASP', 15, GR)
    database(760, 320, .65, PU); Tn(760, 377, 'Database (MySQL)', 15, PU)
    AR(185, 310, 400, 310, IN, 3.4, 11); AR(400, 334, 185, 334, IN, 3.4, 11)
    AR(500, 310, 712, 310, IN, 3.4, 11); AR(712, 334, 500, 334, IN, 3.4, 11)
    Tn(450, 412, 'The page is built when asked, from the data. Changes with the user.', 16, IN)
    save('ch4/03_static_dynamic', W, H)

def structures():
    W, H = 900, 520
    def panel(x, y, title, c):
        rect(x, y, 430, 240, 'white', LG); Tb(x + 215, y + 30, title, 19, c)
    # hierarchical
    panel(10, 10, 'Hierarchical (tree)', OR); G(10, 10)
    node(215, 75, 90, 36, LO, OR, 'Home', 15)
    for i, x in enumerate((95, 215, 335)):
        line(215, 93, x, 132); node(x, 145, 80, 30, LO, OR, f'S{i+1}', 14)
        for dx in (-22, 22):
            line(x, 160, x + dx, 192); node(x + dx, 205, 36, 26, 'white', OR, '', 12)
    E_()
    # linear
    panel(460, 10, 'Linear (sequence)', BL); G(460, 10)
    for i in range(4):
        x = 60 + i * 103; node(x, 130, 70, 44, LB_, BL, f'P{i+1}', 15)
        if i < 3: AR(x + 36, 122, x + 66, 122, BL, 3, 9); AR(x + 66, 140, x + 36, 140, BL, 3, 9)
    Tn(215, 200, 'Next / Previous links, one after another', 15, BL)
    E_()
    # network
    panel(10, 270, 'Network (web linked)', PU); G(10, 270)
    pts = [(215, 70), (330, 120), (290, 205), (140, 205), (100, 120)]
    for i in range(5):
        for j in range(i + 1, 5): line(*pts[i], *pts[j], PU, 2)
    for i, (x, y) in enumerate(pts): node(x, y, 56, 30, LP, PU, 'Home' if i == 0 else f'P{i}', 13)
    E_()
    # hybrid
    panel(460, 270, 'Hybrid (combination)', GR); G(460, 270)
    node(215, 72, 90, 34, LGn, GR, 'Home', 15)
    line(215, 89, 110, 128); line(215, 89, 320, 128)
    node(110, 140, 70, 30, LGn, GR, 'A', 14); node(320, 140, 70, 30, LGn, GR, 'B', 14)
    for k, x in enumerate((65, 155)):
        line(110, 155, x, 186); node(x, 198, 54, 28, 'white', GR, f'A{k+1}', 13)
    line(320, 155, 235, 186)
    for k, x in enumerate((235, 305, 375)):
        node(x, 198, 50, 28, 'white', GR, f'B{k+1}', 13)
        if k < 2: AR(x + 26, 198, x + 44, 198, GR, 2.4, 7)
    Tn(215, 230, 'tree + a linear chain', 14, GR)
    E_()
    save('ch4/04_structures', W, H)

def ftp():
    W, H = 900, 300
    monitor(150, 120, 1.25, OR); Tb(150, 210, 'Your computer', 19, OR); Tn(150, 234, '(local)', 15, OR)
    server(750, 120, 1.15, BL); Tb(750, 210, 'Server', 19, BL); Tn(750, 234, '(remote)', 15, BL)
    AR(240, 95, 670, 95, GR, 5, 15); doc(455, 95, .42, GR); Tb(455, 52, 'Upload: send a file to the server', 17, GR)
    AR(670, 165, 240, 165, PU, 5, 15); doc(455, 165, .42, PU); Tb(455, 222, 'Download: take a file from the server', 17, PU)
    Tn(450, 282, 'Both use FTP (File Transfer Protocol). Example software: WS_FTP, FileZilla.', 16, IN)
    save('ch4/05_ftp', W, H)

def ip():
    W, H = 900, 390
    parts = [('192', '11000000', 'C0'), ('168', '10101000', 'A8'), ('15', '00001111', '0F'), ('5', '00000101', '05')]
    rows = ['Dotted decimal', 'Binary', 'Hexadecimal']
    Tb(110, 40, 'IPv4 address', 20, IN)
    for j, r in enumerate(rows): Tb(140, 108 + j * 54, r, 17, IN, 'end')
    for i, (d, b, h) in enumerate(parts):
        x = 250 + i * 160
        Tb(x + 70, 62, f'Octet {i+1}', 16, BL)
        for j, v in enumerate((d, b, h)):
            rect(x, 82 + j * 54, 140, 40, LB_ if j == 0 else 'white', BL, 6)
            TT(x + 70, 108 + j * 54, v, 19, IN)
        if i < 3:
            for j in range(3): Tb(x + 150, 110 + j * 54, '.', 24, IN)
    Tn(450, 262, '4 octets × 8 bits = 32 bits, so IPv4 has 2³² ≈ 4.3 billion addresses. IPv6 has 128 bits.', 16, IN)
    rect(250, 290, 460, 46, LO, OR, 6); TT(480, 320, '192 . 168 . 15', 19, OR)
    rect(720, 290, 140, 46, LGn, GR, 6); TT(790, 320, '5', 19, GR)
    Tb(480, 360, 'Network ID: the network', 16, OR); Tb(790, 360, 'Host ID: the device', 16, GR)
    Tn(140, 320, 'Class C (/24):', 16, IN)
    save('ch4/06_ip', W, H)

def domain_tree():
    W, H = 900, 420
    globe(450, 42, .5, IN); Tn(490, 48, '(root)', 15, IN, 'start')
    tl = [('.com', 110), ('.org', 230), ('.edu', 350), ('.net', 470), ('.bd', 640)]
    for t, x in tl: line(450, 66, x, 120); node(x, 138, 84, 34, LO, OR, t, 16, True)
    for t, x in (('gov.bd', 530), ('ac.bd', 640), ('com.bd', 750)): line(640, 155, x, 200); node(x, 216, 96, 34, LB_, BL, t, 15, True)
    line(530, 233, 530, 276); node(530, 294, 190, 34, LGn, GR, 'dhakaboard.gov.bd', 15, True)
    line(530, 311, 530, 352); node(530, 370, 230, 34, LP, PU, 'www.dhakaboard.gov.bd', 15, True)
    line(110, 155, 110, 200); node(110, 216, 120, 34, LB_, BL, 'google.com', 15, True)
    Tb(890, 143, 'top level', 15, OR, 'end'); Tb(890, 221, '2nd level', 15, BL, 'end')
    Tb(890, 299, 'the name', 15, GR, 'end'); Tb(890, 375, 'host', 15, PU, 'end')
    Tn(200, 318, 'Read a domain from right to left:', 15, IN); Tn(200, 342, 'country → category → name → host', 15, IN)
    save('ch4/07_domain_tree', W, H)

def url():
    W, H = 900, 300
    segs = [('https://', RD), ('www', PU), ('.', IN), ('dhakaboard', GR), ('.gov', OR), ('.bd', BL), ('/result/', IN), ('index.html', IN)]
    cw = 16.2; tot = cw * sum(len(s) for s, _ in segs); x = 470 - tot / 2; pos = []
    shadow(x - 62, 92, tot + 84, 56, 28); rect(x - 62, 92, tot + 84, 56, 'white', LG, 28, 2.4)
    lock(x - 34, 120, .34, GR)
    for s, c in segs:
        TT(x, 130, s, 27, c, 'start'); pos.append((x, x + cw * len(s))); x += cw * len(s)
    lab = [(0, 'protocol', RD), (1, 'subdomain', PU), (3, 'second-level', GR), (4, 'category', OR), (5, 'country code', BL), (6, 'directory path', IN), (7, 'file', IN)]
    for k, (i, t, c) in enumerate(lab):
        a, b = pos[i]; brace(a + 2, b - 2, 156, c)
        y = 205 if k % 2 == 0 else 235
        line((a + b) / 2, 177, (a + b) / 2, y - 18, c, 1.6); Tb((a + b) / 2, y, t, 15, c)
    a, b = pos[1][0], pos[5][1]; brace(a, b, 84, IN, True); Tb((a + b) / 2, 52, 'domain name', 18, IN)
    Tn(450, 285, 'URL = Uniform Resource Locator: the full address of one file on the web', 16, IN)
    save('ch4/08_url', W, H)

def publish():
    W, H = 900, 400
    steps = [('1', 'Design the', 'web pages', OR, LO, lambda x, y: code(x, y, .72, OR)),
             ('2', 'Register a', 'domain name', PU, LP, lambda x, y: tag(x, y, .72, PU, '.bd')),
             ('3', 'Buy web', 'hosting', BL, LB_, lambda x, y: server(x, y, .66, BL)),
             ('4', 'Upload files', 'with FTP', GR, LGn, lambda x, y: cloud(x, y, .78, GR, 'up')),
             ('5', 'Submit to a', 'search engine', RD, LR, lambda x, y: magnifier(x, y, .64, RD))]
    for i, (n, a, b, c, f, icon) in enumerate(steps):
        x = 95 + i * 177
        card(x - 80, 36, 160, 160, f, c); badge(x, 36, 'Step ' + n, c, 14); icon(x, 95)
        Tb(x, 152, a, 16, c); Tb(x, 175, b, 16, c)
        if i < 4: AR(x + 82, 116, x + 95, 116, IN, 3, 9)
    Tb(450, 232, 'Then anyone can visit:', 17, IN)
    person(110, 320, .7, OR); laptop(200, 322, .8, OR); Tn(160, 386, 'User + browser', 15, OR)
    server(720, 316, .75, BL); doc(790, 330, .4, BL, 'HTML'); Tn(740, 386, 'Web server', 15, BL)
    AR(265, 304, 670, 304, IN, 3.4, 11); AR(670, 334, 265, 334, IN, 3.4, 11)
    Tn(468, 292, 'URL, HTTP request', 15, IN); Tn(468, 358, 'the web page', 15, IN)
    save('ch4/09_publish', W, H)

def element():
    W, H = 900, 250
    segs = [('<p', BL), (' align', PU), ('=', IN), ('"left"', GR), ('>', BL), ('This is HTML class', IN), ('</p>', BL)]
    cw = 17.6; x = 450 - cw * sum(len(s) for s, _ in segs) / 2; pos = []
    for s, c in segs:
        TT(x, 110, s, 30, c, 'start'); pos.append((x, x + cw * len(s))); x += cw * len(s)
    st = (pos[0][0], pos[4][1])
    brace(st[0], st[1], 74, BL, True); Tb((st[0] + st[1]) / 2, 42, 'start tag', 17, BL)
    a, b = pos[6]; brace(a, b, 74, BL, True); Tb((a + b) / 2, 42, 'end tag', 17, BL)
    a, b = pos[1]; brace(a + 18, b, 126, PU); Tb((a + b) / 2 + 9, 170, 'attribute', 15, PU)
    a, b = pos[3]; brace(a, b, 126, GR); Tb((a + b) / 2, 170, 'value', 15, GR)
    a, b = pos[5]; brace(a, b, 126, IN); Tb((a + b) / 2, 170, 'content', 15, IN)
    P([(pos[0][0], 196), (pos[6][1], 196)], OR, 3); Tb(450, 226, 'the whole thing = one HTML element', 18, OR)
    save('ch4/10_element', W, H)

def html_tree():
    W, H = 900, 300
    node(450, 40, 120, 40, LG, IN, '<html>', 17, True)
    node(250, 125, 130, 40, LP, PU, '<head>', 17, True); node(650, 125, 130, 40, LO, OR, '<body>', 17, True)
    line(450, 60, 250, 105); line(450, 60, 650, 105)
    for t, x in (('<title>', 170), ('<meta>', 330)): line(250, 145, x, 190); node(x, 208, 120, 36, 'white', PU, t, 15, True)
    for t, x in (('<h1>', 540), ('<p>', 650), ('<img>', 760)): line(650, 145, x, 190); node(x, 208, 96, 36, 'white', OR, t, 15, True)
    Tn(250, 262, 'information about the page', 15, PU); Tn(250, 284, '(not shown, except the title in the tab)', 14, PU)
    Tn(650, 262, 'everything shown on the page', 15, OR)
    save('ch4/11_html_tree', W, H)

def block_inline():
    W, H = 900, 290
    rect(20, 20, 410, 250, 'white', LG); Tb(225, 52, 'Block-level: starts a new line', 17, BL)
    for i, t in enumerate(('<h1>', '<p>', '<div>', '<table>')):
        rect(40, 70 + i * 47, 370, 38, LB_, BL, 4); TT(225, 95 + i * 47, t + ' takes the full width', 15, BL)
    rect(470, 20, 410, 250, 'white', LG); Tb(675, 52, 'Inline: stays inside the line', 17, GR)
    x = 490
    for t, w in (('text', 52), ('<b>', 52), ('more', 56), ('<a>', 50), ('<img>', 66), ('text', 52)):
        rect(x, 110, w, 38, LGn if t.startswith('<') else 'white', GR, 4); TT(x + w / 2, 135, t, 14, GR); x += w + 4
    Tn(675, 190, 'only as wide as its content', 15, GR); Tn(675, 214, 'examples: a, b, i, span, img', 15, GR)
    save('ch4/12_block_inline', W, H)

def paths():
    W, H = 900, 380
    rows = [(0, 'college/', 'folder'), (1, 'index.html', 'you are here'), (1, 'about.html', ''), (1, 'images/', 'folder'),
            (2, 'logo.png', ''), (1, 'pages/', 'folder'), (2, 'contact.html', '')]
    for i, (lv, n, note) in enumerate(rows):
        y = 52 + i * 44; x = 40 + lv * 40
        if lv: P([(x - 22, y - 36), (x - 22, y - 6), (x - 6, y - 6)], LG, 2)
        (folder(x + 12, y - 6, .3, '#f2a93b') if note == 'folder' else doc(x + 12, y - 6, .28, OR if note else BL))
        TT(x + 34, y, n, 18, OR if note == 'you are here' else IN, 'start')
        if note == 'you are here': Tn(x + 170, y, '← you are here', 15, OR, 'start')
    card(450, 22, 430, 210, LGn, GR); Tb(665, 50, 'Relative path, from index.html', 17, GR)
    for i, (h, m) in enumerate((('about.html', 'same folder'), ('images/logo.png', 'into a folder'), ('pages/contact.html', 'into a folder'))):
        TT(470, 84 + i * 30, h, 16, GR, 'start'); Tn(866, 84 + i * 30, m, 14, IN, 'end')
    Tb(665, 186, 'From pages/contact.html:', 15, GR); TT(470, 214, '../index.html', 16, GR, 'start'); Tn(866, 214, '.. = one folder up', 14, IN, 'end')
    card(450, 250, 430, 110, LR, RD); Tb(665, 278, 'Absolute path: the full address', 17, RD)
    TT(470, 310, 'https://www.college.edu.bd/about.html', 14, RD, 'start'); TT(470, 340, 'C:\\college\\about.html', 15, RD, 'start')
    save('ch4/13_paths', W, H)

def table_merge():
    W, H = 900, 300
    def grid(ox, merged, lab):
        cw, ch = 110, 56
        for r in range(3):
            for c in range(3):
                rect(ox + c * cw, 40 + r * ch, cw, ch, 'white', LG, 0, 1.6)
        mx, my, mw, mh = merged
        rect(ox + mx * cw, 40 + my * ch, mw * cw, mh * ch, LO, OR, 0, 3); TT(ox + (mx + mw / 2) * cw, 40 + (my + mh / 2) * ch + 6, lab, 16, OR)
    Tb(215, 26, 'colspan = merge cells sideways', 17, OR); grid(50, (0, 0, 2, 1), 'colspan="2"')
    Tb(685, 26, 'rowspan = merge cells downwards', 17, OR); grid(520, (0, 0, 1, 2), 'rowspan="2"')
    Tn(215, 245, 'that row needs one <td> fewer', 15, IN); Tn(685, 245, 'the next row needs one <td> fewer', 15, IN)
    Tn(450, 280, 'Write colspan or rowspan in the first (top-left) cell of the merged cells.', 16, IN)
    save('ch4/14_table_merge', W, H)

def spacing():
    W, H = 900, 260
    rect(60, 40, 780, 170, '#eef1f4', IN, 0, 2)
    for x in (100, 470):
        rect(x, 70, 330, 110, 'white', BL, 0, 2.4)
        rect(x + 40, 100, 250, 50, LB_, BL, 0, 1.2); Tb(x + 165, 132, 'cell content', 17, BL)
        AR(x + 4, 125, x + 38, 125, GR, 2.4, 8); AR(x + 38, 125, x + 4, 125, GR, 2.4, 8)
    Tb(60, 240, 'cellpadding: inside a cell (border to content)', 16, GR, 'start')
    AR(432, 125, 468, 125, RD, 2.4, 8); AR(468, 125, 432, 125, RD, 2.4, 8)
    Tb(450, 62, 'cellspacing', 16, RD); Tb(840, 240, 'cellspacing: between two cells', 16, RD, 'end')
    save('ch4/15_spacing', W, H)

def layout():
    W, H = 660, 380
    browser(20, 16, 620, 344, 'www.college.edu.bd')
    B(40, 66, 580, 50, LB_, BL, 'Header: title, logo', z=17, c=BL)
    B(40, 124, 580, 36, LP, PU, 'Navigation: links to pages', z=16, c=PU)
    B(40, 168, 150, 120, LGn, GR, 'Sidebar', z=16, c=GR)
    B(198, 168, 422, 120, LO, OR, 'Main content', z=18, c=OR)
    B(40, 296, 580, 44, '#eef1f4', IN, 'Footer: copyright, contact', z=16)
    save('ch4/16_layout', W, H)

def grid_method():
    W, H = 900, 330
    ox, oy, cw, ch = 140, 50, 150, 46
    cells = [(0, 0, 1, 1, 'Student Name', True), (0, 1, 1, 3, 'Harry Porter', False), (1, 0, 3, 1, 'Compulsory', True),
             (1, 1, 1, 3, 'Bangla', False), (2, 1, 1, 3, 'English', False), (3, 1, 1, 3, 'ICT', False),
             (4, 0, 1, 1, 'Optional', True), (4, 1, 1, 1, 'Physics', False), (4, 2, 1, 1, 'Math', False), (4, 3, 1, 1, 'Biology', False)]
    for c in range(4): Tn(ox + c * cw + cw / 2, oy - 14, f'col {c+1}', 14, LG)
    for r in range(5): Tn(ox - 14, oy + r * ch + ch / 2 + 5, f'row {r+1}', 14, LG, 'end')
    for r, c, rs, cs, t, th in cells:
        rect(ox + c * cw, oy + r * ch, cs * cw, rs * ch, LO if (rs > 1 or cs > 1) else 'white', OR if (rs > 1 or cs > 1) else LG, 0, 2)
        Tb(ox + (c + cs / 2) * cw, oy + (r + rs / 2) * ch + 6, t, 15, IN) if th else Tn(ox + (c + cs / 2) * cw, oy + (r + rs / 2) * ch + 6, t, 15, IN)
    Tn(ox + 3.55 * cw, oy + 0.5 * ch + 6, 'colspan="3"', 13, OR); Tn(ox + 0.5 * cw, oy + 2.5 * ch + 24, 'rowspan="3"', 13, OR)
    Tn(450, 312, '4 columns, 5 rows. Count the cells each <tr> must write: 2, 2, 1, 1, 4.', 16, IN)
    save('ch4/17_grid_method', W, H)

ALL = ['internet_www', 'web_works', 'static_dynamic', 'structures', 'ftp', 'ip', 'domain_tree', 'url', 'publish', 'element',
       'html_tree', 'block_inline', 'paths', 'table_merge', 'spacing', 'layout', 'grid_method']
for f in (sys.argv[1:] or ALL): globals()[f]()
