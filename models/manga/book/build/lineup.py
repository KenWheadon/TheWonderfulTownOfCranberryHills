"""lineup.py : the Line-up spread, book pages 254 and 255 (pages/lineup1.png, pages/lineup2.png).

Takes the inked `lineup` shot (print-art/book/lineup.png and its figure mask lineup_a.png, made with the
`lineup` panel in book_panels.py, see ../TODO.md) and draws the rest around it: the height chart, the
title, number plates 1 to 9, the fire hydrant with its sweat, and Shrimp's huge shadow over everyone.
The figures are cut apart and spaced so that nobody stands in the fold between the two pages.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from design import *

SRC = M + '/print-art/book/'
art_ = Image.open(SRC + 'lineup.png').convert('RGB'); mask = Image.open(SRC + 'lineup_a.png').convert('L')   # art at 2x, mask at 1x
mask2 = mask.resize(art_.size, Image.LANCZOS)
A = np.asarray(mask) > 128
SW = 2 * W                      # the spread, 4276 wide
K_ = .80                        # figure scale
PXM = 476.7 / .78 * K_          # pixels per metre after scaling (slots are .78 m apart in the shot)
FT = PXM * .3048
F = 2560                        # floor line

# ---- cut the eight figures apart: the shot puts them .78 m apart, centred on these columns
C0, STEP = 245, 476.7
cuts = [0]
for i in range(1, 8):
    m = int(C0 + (i - .5) * STEP); lo, hi = m - 150, m + 150
    cuts.append(lo + int(np.argmin(A[:, lo:hi].sum(0))))
cuts.append(3900)               # the hydrant stand-in sits right of the pig man; the real one is drawn
figs = []
for i in range(8):
    x0, x1 = cuts[i], cuts[i + 1]; sub = A[:, x0:x1]; ys, xs = np.nonzero(sub)
    bb = (x0 + xs.min(), ys.min(), x0 + xs.max() + 1, ys.max() + 1)
    b2 = tuple(2 * v for v in bb); f = art_.crop(b2).convert('RGBA'); f.putalpha(mask2.crop(b2))
    f = f.resize((int(f.width * K_ / 2), int(f.height * K_ / 2)), Image.LANCZOS); figs.append(f)

# ---- the wall and the height chart
im = Image.new('RGB', (SW, H), WH); d = ImageDraw.Draw(im)
for k in range(1, 9):
    y = int(F - k * FT); d.line((0, y, SW, y), fill=K, width=6 if k % 2 == 0 else 3)
    for x in (190, SW - 190):
        d.text((x, y - 8), f"{k} FT", font=BANG(56), fill=K, anchor='md')
    hy = int(F - (k - .5) * FT)
    for x0 in (0, SW - 120, W - 60): d.line((x0, hy, x0 + 120, hy), fill=K, width=3)
d.rectangle((0, F, SW, H), fill=K)
fl = dots((SW, H - F), step=20, r=5, col=(70, 70, 70)); im.paste(fl, (0, F), fl)
d.line((0, F, SW, F), fill=WH, width=6)

# ---- people, left page 1-4, right page 5-8, then the hydrant
X = [470, 880, 1290, 1690, 2500, 2880, 3270, 3620]
for i, (f, x) in enumerate(zip(figs, X)): im.paste(f, (int(x - f.width / 2), F - f.height + 6), f)
hyd_h = int(1.0 * PXM); hx = 3890          # the red hydrant from Served Cold, still in the hat
hy = Image.open(M + '/print-art/chapter-5/3c.png').convert('RGBA'); hm = Image.open(M + '/print-art/chapter-5/3c_a.png').convert('L').resize(hy.size, Image.LANCZOS)
hy.putalpha(hm); hy = hy.crop(hm.getbbox()); hy = hy.resize((int(hy.width * hyd_h / hy.height), hyd_h), Image.LANCZOS)
im.paste(hy, (int(hx - hy.width / 2), F + 6 - hy.height), hy)
def drop(cx, cy, r):
    """a sweat drop: round at the bottom, pointed on top"""
    import math
    pts = [(cx, cy - 2.6 * r)] + [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(-35, 216, 10)]
    d.polygon(pts, fill=WH, outline=K, width=7)
    d.arc((cx - r * .55, cy - r * .55, cx + r * .55, cy + r * .55), 200, 260, fill=K, width=5)
for (dx, dy, s) in [(-125, -hyd_h + 60, 1.4), (125, -hyd_h + 10, 1.1), (-150, -hyd_h + 250, .8), (130, -hyd_h + 200, .75)]:
    drop(hx + dx, F + dy, int(26 * s))

# ---- Shrimp's shadow over everyone: his silhouette as a dark dot screen
s = Image.open(ART + 'shrimp.png').convert('RGBA'); s = s.crop(s.getbbox()); a = s.getchannel('A')
sh_h = 2700; a = a.resize((int(a.width * sh_h / a.height), sh_h), Image.LANCZOS).point(lambda v: 255 if v > 100 else 0)
sd = dots(a.size, step=15, r=4, col=K)
sx, sy = SW // 2 - a.width // 2 + 150, F - sh_h + 520                # his feet are off the bottom, in front of the wall
cut = Image.fromarray((np.asarray(sd.getchannel('A')) * (np.asarray(a) > 0)).astype(np.uint8))
im.paste(sd, (sx, sy), cut)

# ---- number plates and titles
for i, x in enumerate(X + [hx]):
    r = (x - 85, F + 50, x + 85, F + 190); d.rectangle(r, fill=WH, outline=K, width=8)
    d.text((x, F + 122), str(i + 1), font=BANG(110), fill=R if i == 8 else K, anchor='mm')
title(im, 'THE LINE-UP', 760, 330, 230, rot=-3)
d.text((SW - 190, 300), 'CRANBERRY HILLS POLICE DEPT.', font=BANG(80), fill=K, anchor='rm')
d.text((SW - 190, 390), 'Look straight ahead. Do not look at the shadow.', font=CI(44), fill=K, anchor='rm')

im.crop((0, 0, W, H)).save(OUT + 'lineup1.png', dpi=(300, 300))
im.crop((W, 0, SW, H)).save(OUT + 'lineup2.png', dpi=(300, 300))
print('cuts', cuts)
