"""edges.py : five signs inside finished pictures that ran over the safe line (Ken, December 29: nothing to read in the bleed area).
Makes the book's own pages in ../chapters/; the chapter files in ../../pages/ stay as they are. Chapters 9 to 12 do this by themselves, in comic.py.
    page 32 and 57: the wall's own dots over OYSTER BAR.  57: EXTRA CRUNCH a little higher on the bag.  50: POLICE smaller, whole, on the car door.
    278: FIRST NATIONAL BANK a little lower.   Usage: python edges.py Inter-ExtraBold.otf"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); M = os.path.dirname(B); K = (9, 9, 9)
def wall(im, poly, at):
    """fills poly with the dots found at `at` (a clean 60 x 60 piece of the same wall). The screen repeats every 10 px"""
    a = np.asarray(im); x, y = at; x -= x % 10; y -= y % 10; t = np.median(a[y:y + 60, x:x + 60].reshape(6, 10, 6, 10, 3), axis=(0, 2)); w, h = im.size
    f = Image.fromarray(np.tile(t, (h // 10 + 1, w // 10 + 1, 1))[:h, :w].astype(np.uint8)); m = Image.new('L', im.size); ImageDraw.Draw(m).polygon(poly, fill=255); im.paste(f, (0, 0), m)
def page(d, n): return Image.open(f'{M}/pages/{d}/{n}.png').convert('RGB')
def save(im, d, n): os.makedirs(f'{B}/chapters/{d}', exist_ok=True); im.save(f'{B}/chapters/{d}/{n}.png', optimize=True, dpi=(300, 300)); print(d, n)
im = page('noise-complaint', '27'); wall(im, [(1550, 299), (2138, 122), (2138, 421), (1550, 533)], (1440, 400)); save(im, 'noise-complaint', '27')
im = page('root-cause', '08'); wall(im, [(1470, 655), (2138, 543), (2138, 670), (1470, 750)], (1460, 670))
r = (1245, 2855, 1640, 3068); c = im.crop(r); im.paste((255, 255, 255), r); im.paste(c, (r[0] - 8, r[1] - 175)); save(im, 'root-cause', '08')
im = page('root-cause', '01'); d = ImageDraw.Draw(im); d.rectangle((0, 2612, 310, 2718), fill=(255, 255, 255)); f = ImageFont.truetype(sys.argv[1], 84); t = Image.new('L', (420, 140)); ImageDraw.Draw(t).text((210, 70), 'POLICE', font=f, fill=255, anchor='mm')
t = t.transform(t.size, Image.AFFINE, (1, .14, -10, 0, 1, 0), Image.BICUBIC).rotate(-2.5, Image.BICUBIC); im.paste(K, (108, 2595), t); save(im, 'root-cause', '01')
im = page('farty-boys', '23'); p = [(430, 160), (1650, 45), (1650, 235), (430, 325)]      # 278: FIRST NATIONAL BANK 50 px lower on its beam; the dots repeat every 10 px, so they still fit
m = Image.new('L', im.size); ImageDraw.Draw(m).polygon(p, fill=255); im.paste(im.copy(), (0, 50), m); save(im, 'farty-boys', '23')
