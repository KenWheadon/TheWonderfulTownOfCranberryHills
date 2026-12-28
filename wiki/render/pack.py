"""Turns the renders in OUT (default: out) into the small WebP files the wiki uses.

Usage: python3 wiki/render/pack.py [OUT]
Writes wiki/art/people/<id>.webp, wiki/art/cameo/*.webp and wiki/art/heights.json
(each citizen's height in metres, read from the render logs, for the line-up).
"""
import glob, json, os, re, sys
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'art')


def crop(im, pad=6):
    x0, y0, x1, y1 = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))


def save(im, path, size):
    im.thumbnail((size, size), Image.LANCZOS)
    im.save(path, 'WEBP', quality=82, method=6)


os.makedirs(f'{ART}/people', exist_ok=True); os.makedirs(f'{ART}/cameo', exist_ok=True)
heights = {}
for f in glob.glob(f'{OUT}/*.png'):
    n = os.path.basename(f)[:-4]
    if n.isdigit():
        save(crop(Image.open(f).convert('RGBA')), f'{ART}/people/{n}.webp', 360)
        m = re.findall(r'framed \(([\d.]+), ([\d.]+), ([\d.]+)\)', open(f'{OUT}/log_{n}.txt').read())
        if m: heights[n] = round(float(m[-1][2]), 2)
    elif n in ('gun', 'spag', 'snail'):
        save(crop(Image.open(f).convert('RGBA')), f'{ART}/cameo/{n}.webp', 260 if n == 'spag' else 300)
fly = [Image.open(f).convert('RGBA') for f in sorted(glob.glob(f'{OUT}/fly*.png'))]
if fly:   # one box for every frame, so the frames line up
    bbs = [f.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox() for f in fly]
    bb = (min(b[0] for b in bbs) - 4, min(b[1] for b in bbs) - 4, max(b[2] for b in bbs) + 4, max(b[3] for b in bbs) + 4)
    for i, f in enumerate(fly):
        save(f.crop(bb), f'{ART}/cameo/fly{i + 1}.webp', 300)
if heights:
    json.dump(heights, open(f'{ART}/heights.json', 'w'), sort_keys=True, indent=0)
print(len(heights), 'portraits')
