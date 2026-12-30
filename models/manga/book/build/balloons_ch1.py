"""balloons_ch1.py : moves the chapter 1 (Al Dente) balloons whose outline crossed the 150 px safe line,
in the finished page files. Chapter 1's inked panels at this version are not in the repository, so it
cannot be lettered again with page.py like the other chapters. Each balloon (fill, outline, words, tail)
is lifted out inside a given box and put back moved inward; the strip it leaves is filled with the art
next to it, copied across by whole dot-screen periods (9.9 px) so the dots line up. Ken, Dec 29.
Run once, on the files as they were before; it does not check whether it already ran."""
import os, sys, numpy as np, cv2
from PIL import Image
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'pages', 'al-dente')
# page, box round the balloon, a point inside it, dark inside (the mirror balloon), move (x, y) in dot periods
MOVES = [('22', (1450, 90, 2120, 530), (1880, 230), True, (-99, 40)),     # YOU DROP IT. (the mirror), outer edge
         ('18', (100, 360, 1060, 680), (300, 600), False, (30, 0)),       # BUT I HAVE TO TAKE YOUR BADGE. (spine side)
         ('18', (80, 830, 430, 1230), (150, 900), False, (50, 0)),        # TAKE? (spine side)
         ('18', (1380, 1170, 2120, 1400), (1550, 1240), False, (-99, 0), True)] # THAT'S THEFT. (outer edge)
def balloon(a, box, seed, dark, cut=False):
    g = a.mean(2); m = ((g <= 40) if dark else (g >= 230)).astype(np.uint8)
    cl = np.zeros_like(m); x0, y0, x1, y1 = box; cl[y0:y1, x0:x1] = m[y0:y1, x0:x1]
    if cut: cl = cv2.morphologyEx(cl, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))      # cut a thin white gutter that touches it (and the tail with it)
    n, lb = cv2.connectedComponents(cl, connectivity=4); k = (lb == lb[seed[1], seed[0]]).astype(np.uint8)
    cs, _ = cv2.findContours(k, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); filled = np.zeros_like(k); cv2.drawContours(filled, cs, -1, 1, -1)
    r = 51 if dark else 27          # the mirror balloon's white outline is thicker than a black one
    return cv2.dilate(filled, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r)))      # with its outline
def shift(x, dx, dy):
    o = np.zeros_like(x); H, W = x.shape[:2]
    o[max(0, dy):H + min(0, dy), max(0, dx):W + min(0, dx)] = x[max(0, -dy):H - max(0, dy), max(0, -dx):W - max(0, dx)]; return o
def move(a, B, dx, dy=0):
    out = a.copy(); H, W = B.shape; sB = shift(B, dx, dy); sa = shift(a, dx, dy)
    hole = (B > 0) & (sB == 0)            # where the balloon was and is no more
    # where to copy from: along the move, away from the balloon; then straight up or down by whole dot periods
    offs = [(dx * k, dy * k) for k in range(1, 8)] + [(0, s * 10 * k) for k in range(4, 40, 2) for s in (1, -1)]
    for ox, oy in offs:
        ys, xs = np.nonzero(hole)
        if not len(ys): break
        sx, sy = xs - ox, ys - oy; ok = (sx >= 0) & (sx < W) & (sy >= 0) & (sy < H)
        ok[ok] &= (B[sy[ok], sx[ok]] == 0) & (sB[sy[ok], sx[ok]] == 0)
        out[ys[ok], xs[ok]] = a[sy[ok], sx[ok]]; hole[ys[ok], xs[ok]] = False
    return np.where(sB[..., None] > 0, sa, out)
if __name__ == '__main__':
    for page, box, seed, dark, (dx, dy), *cut in MOVES:
        f = f'{P}/{page}.png'; a = np.asarray(Image.open(f).convert('RGB')).copy()
        B = balloon(a, box, seed, dark, bool(cut)); ys, xs = np.nonzero(B); print(page, 'balloon', xs.min(), ys.min(), xs.max(), ys.max(), 'moved', dx, dy)
        Image.fromarray(move(a, B, dx, dy)).save(f, dpi=(300, 300))
