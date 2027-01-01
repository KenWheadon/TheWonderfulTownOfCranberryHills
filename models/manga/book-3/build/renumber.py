"""renumber.py CHAPTER.pdf OLD NEW : new book page numbers in a chapter's rough PDF, when a chapter before it changed its length. Nothing is drawn again.

    python build/renumber.py ../tunnel-vision-chapter-15-rough.pdf 83 75      # its cover was on page 83 and is now on 75

OLD and NEW must both be odd: a page may not move from the right to the left. Change FIRST in ../source/film/trim.py to NEW as well, then run plan.py.
Only pages that really show the old number are touched, and it says how many. Finished pages at 300 dpi are lettered again instead: page.py in the chapter's workspace."""
import os, sys, zlib
import numpy as np, pikepdf
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../../source/film')
import trim
FONT = HERE + '/../../source/fonts/ComicNeue-Bold.ttf'; Q = 8
def glyph(n, size, k, x, y):
    """the number n as page.py sets it, 0..1 ink, with its middle at x, y"""
    im = Image.new('L', (size[0] * Q, size[1] * Q), 0); ImageDraw.Draw(im).text((x * Q, y * Q), str(n), font=ImageFont.truetype(FONT, 34 * k * Q), fill=255, anchor='mm'); return np.asarray(im.resize(size, Image.LANCZOS), np.float32) / 255
def main(pdf, old, new):
    if old % 2 == 0 or new % 2 == 0: sys.exit('A chapter starts on a right-hand page: both numbers must be odd')
    i = done = 0; miss = []
    with pikepdf.open(pdf, allow_overwriting_input=True) as d:
        for p in d.pages:
            X = list(p.get('/Resources', {}).get('/XObject', {}).values()) if '/Resources' in p else []; X = [x for x in X if x.get('/Subtype') == '/Image']
            if not X: continue      # the script in front
            x = X[0]; im = pikepdf.PdfImage(x).as_pil_image(); n = old + i; i += 1
            if im.mode != 'P': sys.exit(f'page {n}: expected a picture with a palette, this one is {im.mode}')
            l, t, r, b = trim.cut(n); k = im.width / (r - l); cx, cy = (trim.NUM[0] - l) * k, (trim.NUM[1] - t) * k; w, h = 84, 26; x0, y0 = round(cx - w / 2), round(cy - h / 2)
            a = np.asarray(im).copy(); pal = np.array(im.getpalette('RGB'), np.int32).reshape(-1, 3); s = pal[a[y0:y0 + h, x0:x0 + w]]; g = s.mean(2); edge = np.concatenate([g[0], g[-1], g[:, 0], g[:, -1]])
            if edge.max() - edge.min() > 8: continue      # a full-page picture: it has no number
            if s[0].max(1).mean() - s[0].min(1).mean() > 60: continue      # the same, where the picture is flat red there
            bg = edge.mean(); ink = np.abs(g - bg) / 246; T = glyph(n, (w, h), k, cx - x0, cy - y0)
            if ink.sum() < 5: continue
            if (ink * T).sum() / max(1e-6, np.sqrt((ink ** 2).sum() * (T ** 2).sum())) < .80: miss.append(n); continue
            N = glyph(new + i - 1, (w, h), k, cx - x0, cy - y0)[..., None]; B = np.full(3, 255. if bg > 128 else 9.); F = 264. - B; c = B * (1 - N) + F * N
            a[y0:y0 + h, x0:x0 + w] = np.abs(c[:, :, None] - pal[None, None]).sum(3).argmin(2)
            x.write(zlib.compress(a.astype(np.uint8).tobytes(), 9), filter=pikepdf.Name.FlateDecode); x.BitsPerComponent = 8
            if '/DecodeParms' in x: del x['/DecodeParms']
            done += 1
        if miss: sys.exit(f'{os.path.basename(pdf)}: pages {miss} show another number than expected, so nothing was changed. Is {old} right?')
        d.save(pdf)
    print(f'{os.path.basename(pdf)}: {done} of {i} pages have a number, now {new} to {new + i - 1}')
if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
