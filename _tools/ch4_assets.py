# Pictures used by the HTML examples of Chapter 4 (html/assets/). Run: python _tools/ch4_assets.py
# Simple drawn pictures, so every example has a real image file to load.
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'html', 'assets'); os.makedirs(OUT, exist_ok=True)
F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)

def campus():  # a college building under a blue sky
    im = Image.new('RGB', (400, 240), '#bfe3ff'); d = ImageDraw.Draw(im)
    d.rectangle([0, 190, 400, 240], fill='#5cb85c')
    d.rectangle([90, 90, 310, 190], fill='#e9d8b4', outline='#8a6d3b', width=3)
    d.polygon([(70, 92), (200, 30), (330, 92)], fill='#b5543c')
    for x in (115, 165, 235, 285):
        d.rectangle([x - 12, 110, x + 12, 140], fill='#7fb3d5', outline='#555')
    d.rectangle([182, 140, 218, 190], fill='#8a6d3b')
    d.ellipse([20, 20, 70, 70], fill='#ffd84d')
    d.text((200, 214), 'campus.jpg', font=F(18), fill='white', anchor='mm')
    im.save(os.path.join(OUT, 'campus.jpg'), quality=92)

def logo():  # round college logo
    im = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([4, 4, 156, 156], fill='#2f7fd0'); d.ellipse([18, 18, 142, 142], fill='white')
    d.text((80, 72), 'ICT', font=F(44), fill='#2f7fd0', anchor='mm'); d.text((80, 112), 'logo.png', font=F(16), fill='#ef7d1a', anchor='mm')
    im.save(os.path.join(OUT, 'logo.png'))

def campus_map():  # image map: a library rectangle and an ICT lab circle at the coordinates the example uses
    im = Image.new('RGB', (320, 180), '#f3f6f9'); d = ImageDraw.Draw(im)
    d.rectangle([10, 20, 130, 100], fill='#fff1e2', outline='#ef7d1a', width=3); d.text((70, 60), 'Library', font=F(20), fill='#ef7d1a', anchor='mm')
    d.ellipse([190, 40, 290, 140], fill='#e6f7ef', outline='#16a06a', width=3); d.text((240, 90), 'ICT Lab', font=F(20), fill='#16a06a', anchor='mm')
    d.text((70, 150), 'map.png', font=F(16), fill='#8996a1', anchor='mm')
    im.save(os.path.join(OUT, 'map.png'))

def poster():  # video poster
    im = Image.new('RGB', (320, 180), '#2b3943'); d = ImageDraw.Draw(im)
    d.polygon([(140, 60), (140, 120), (190, 90)], fill='white'); d.text((160, 150), 'poster.jpg', font=F(16), fill='#b9c3cc', anchor='mm')
    im.save(os.path.join(OUT, 'poster.jpg'), quality=92)

def background():  # light tile for body background
    im = Image.new('RGB', (80, 80), '#fff8dc'); d = ImageDraw.Draw(im)
    d.ellipse([30, 30, 50, 50], fill='#ffe7a8')
    im.save(os.path.join(OUT, 'bg.jpg'), quality=92)

def banner():
    im = Image.new('RGB', (900, 120), '#2f7fd0'); d = ImageDraw.Draw(im)
    d.text((450, 60), 'ICT Students Support Forum   (banner.jpg)', font=F(34), fill='white', anchor='mm')
    im.save(os.path.join(OUT, 'banner.jpg'), quality=92)

for f in (campus, logo, campus_map, poster, background, banner): f()
print('assets in', os.path.normpath(OUT))
