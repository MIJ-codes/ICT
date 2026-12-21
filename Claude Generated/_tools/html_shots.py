# Real browser outputs for Chapter 4. Run: python _tools/html_shots.py [stem ...]
# Each html/NN_name.html is opened in headless Chrome and screenshotted to Figures/ch4/html/NN_name.png.
# A file that is only body content (does not start with <!DOCTYPE, <html or <frameset) is wrapped in the
# standard skeleton below before rendering; the listing in the notes shows the file as written.
# All shots use the same viewport width, so text has the same size on every page of the notes.
import os, sys, glob, subprocess, tempfile
from PIL import Image, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', 'html'))
OUT = os.path.normpath(os.path.join(HERE, '..', 'Figures', 'ch4', 'html'))
CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
WIDTH = 560                       # CSS pixels
WIDE = {'42_div_layout': 760}   # pages that need a wider window (project/ pages are 760 too)
WAIT = {'15_marquee': 3000, 'project/index': 6000}       # ms of page time before the shot (moving text)
HEIGHT = {'25_bg_image': 150, '29_frameset': 200}   # pages that fill the window: fixed height (CSS px)
SKELETON = '<!DOCTYPE html>\n<html>\n<head>\n<meta charset="UTF-8">\n<title>{t}</title>\n</head>\n<body>\n{b}\n</body>\n</html>\n'
os.makedirs(OUT, exist_ok=True)

def title_of(text, stem):
    if '<title>' in text: return text.split('<title>')[1].split('</title>')[0].strip()
    return stem + '.html'

def shoot(path):
    stem = os.path.relpath(path, SRC)[:-5].replace('\\', '/')   # e.g. 12_style or project/index
    name = os.path.basename(stem)
    text = open(path, encoding='utf-8').read()
    full = text.lstrip().lower().startswith(('<!doctype', '<html', '<frameset'))
    page = path
    if not full:
        page = os.path.join(os.path.dirname(path), '_render_' + name + '.html')
        open(page, 'w', encoding='utf-8').write(SKELETON.format(t=name + '.html', b=text.rstrip()))
    w = 760 if stem.startswith('project/') else WIDE.get(stem, WIDTH); png = os.path.join(OUT, stem + '.png')
    os.makedirs(os.path.dirname(png), exist_ok=True)
    prof = os.path.join(tempfile.gettempdir(), 'ict_html_shots')
    cmd = [CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
           f'--window-size={w},1400', f'--virtual-time-budget={WAIT.get(stem, 1500)}', '--user-data-dir=' + prof,
           '--autoplay-policy=user-gesture-required', '--run-all-compositor-stages-before-draw', '--screenshot=' + png, 'file:///' + page.replace('\\', '/')]
    if stem in WAIT:   # moving content: real Chrome tab, real waiting time (headless quick shots freeze marquee)
        subprocess.run(['node', os.path.join(HERE, 'shot_live.mjs'), 'file:///' + page.replace('\\', '/'), png, str(w), str(WAIT[stem])],
                       capture_output=True, timeout=120)
    else:
        subprocess.run(cmd, capture_output=True, timeout=120)
    if page != path: os.remove(page)
    im = Image.open(png).convert('RGB')
    bg = Image.new('RGB', im.size, im.getpixel((im.width - 1, im.height - 1)))
    box = ImageChops.difference(im, bg).getbbox()
    bottom = min(im.height, (box[3] if box else 60) + 24)
    if stem in HEIGHT: bottom = HEIGHT[stem] * 2
    im.crop((0, 0, im.width, max(bottom, 80))).save(png)
    return stem, title_of(text, name)

if __name__ == '__main__':
    stems = sys.argv[1:]
    files = [os.path.join(SRC, s + '.html') for s in stems] if stems else sorted(glob.glob(os.path.join(SRC, '[0-9]*.html'))) + sorted(glob.glob(os.path.join(SRC, 'project', '*.html')))
    for f in files: print(*shoot(f))
