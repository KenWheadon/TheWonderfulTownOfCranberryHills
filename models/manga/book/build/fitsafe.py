"""fitsafe.py [PAGE..] : pulls everything on a gingham bonus page inside the safe area (150 px from every edge
of the file, Ken's margin check, Dec 29). The page's own drawing (titles, boxes, art) is lifted off the red
gingham, shrunk just enough to fit with a little room to spare, centred where it was, and laid on fresh
gingham. Pages already inside are left as they are, so it is safe to run again."""
import os, sys, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from design import *
PAGES = sys.argv[1:] or ['contents', 'case1', 'tally', 'res1', 'res2', 'case2', 'author', 'thanks', 'sfx1', 'sfx2']
T = Image.open(BOOKDIR + '/build/ging_tile.png').convert('RGB'); tile = np.asarray(T)
def gingham(dy=0):
    big = np.tile(tile, (H // tile.shape[0] + 3, W // tile.shape[1] + 2, 1)); o = (-dy) % tile.shape[0]
    return big[o:o + H, :W]
BOX = (175, 175, W - 175, 2850)          # inside the safe area, clear of the page-number box at the foot
for n in PAGES:
    f = OUT + n + '.png'; a = np.asarray(Image.open(f).convert('RGB')).astype(np.int16)
    g = min((gingham(dy) for dy in (0, -1, 1)), key=lambda q: np.abs(a[2950:3075].astype(int) - q[2950:3075]).mean()).astype(np.int16)
    # the gingham is only red and white; everything drawn on it has black in it (outlines, borders, words)
    d = ((a.max(2) < 90)).astype(np.uint8); d[2860:, 980:1160] = 0      # the old page number goes; the build draws it
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    cs, _ = cv2.findContours(d, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(d)
    cs = [c for c in cs if cv2.contourArea(c) > 2500]; cv2.drawContours(m, cs, -1, 1, -1)
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))      # with the red blob behind a title
    ys, xs = np.nonzero(m); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    if x0 >= 150 and y0 >= 150 and x1 <= W - 150 and y1 <= 2860: print(n, 'already inside', (x0, y0, x1, y1)); continue
    s = min(1, (BOX[2] - BOX[0]) / (x1 - x0), (BOX[3] - BOX[1]) / (y1 - y0))
    w, h = round((x1 - x0) * s), round((y1 - y0) * s)
    cx = min(max((x0 + x1) / 2, BOX[0] + w / 2), BOX[2] - w / 2); cy = min(max((y0 + y1) / 2, BOX[1] + h / 2), BOX[3] - h / 2)
    art = Image.fromarray(a[y0:y1, x0:x1].astype(np.uint8)).resize((w, h), Image.LANCZOS)
    mk = Image.fromarray((m[y0:y1, x0:x1] * 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
    out = Image.fromarray(g.astype(np.uint8)); out.paste(art, (round(cx - w / 2), round(cy - h / 2)), mk)
    out.save(f, dpi=(300, 300)); print(n, 'was', (x0, y0, x1, y1), 'scaled', round(s, 3))
