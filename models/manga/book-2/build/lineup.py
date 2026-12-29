"""lineup.py : the line-up spread (pages/lineup1.png, lineup2.png) and page 128, the four who looked loud (pages/loud.png). Takes the inked `lineup2` shot (../print-art/lineup2.png, mask lineup2_a.png;
staged in book_panels.py) and draws the rest: a wall that measures loudness, the title, plates 1 to 10, and the cricket from chapter 7.
Nobody stands in the fold: five on the left page, four and the cricket on the right.
Number 5 is the man in the barrel and number 8 the man in the tie, both from chapter 10 (`lineup3`, book_panels10.py). The Fashion Police (`window3`) look on from behind the glass."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../../book/build']
from design import *
import plan
PB = plan.BOOK + '/print-art/'; art_ = Image.open(PB + 'lineup2.png').convert('RGB'); m2 = Image.open(PB + 'lineup2_a.png').convert('L').resize(art_.size, Image.LANCZOS); A = np.asarray(m2) > 128
SW = 2 * W; F = 2560; cols = A.sum(0)
def cut_at(lo, hi): return lo + int(np.argmin(cols[lo:hi]))
C = [round(v / 1260 * art_.width) for v in (103, 247, 370, 475, 632, 750, 853, 1003, 1118)]      # where each of the nine stands
E = [0] + [cut_at(a + 40, b - 40) for a, b in zip(C, C[1:])] + [art_.width]
# the librarian and the mime, and the shirt and the bread, touch: cut them apart by connected pieces instead of a straight line
import cv2
n, lb, st, ce = cv2.connectedComponentsWithStats(A.astype(np.uint8)); figs = []
def piece(i):
    x0, x1 = E[i], E[i + 1]; k = np.zeros_like(A)
    for j in range(1, n):
        if st[j, 4] < 60: continue
        a, b = st[j, 0], st[j, 0] + st[j, 2]; cx = ce[j][0]
        whole = sum(a <= c <= b for c in C) <= 1      # a piece with one person in it stays whole, even where it leans over the line
        if whole:
            if min(range(9), key=lambda q: abs(C[q] - cx) - (0 if q != 8 else 160)) == i: k |= lb == j
        else: q = lb == j; q = q.copy(); q[:, :x0] = False; q[:, x1:] = False; k |= q
    ys, xs = np.nonzero(k); bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1); f = art_.crop(bb).convert('RGBA'); f.putalpha(Image.fromarray((np.asarray(m2) * k).astype(np.uint8)).crop(bb)); return f, bb
P = [piece(i) for i in range(9)]; foot = np.median([bb[3] for _, bb in P[1:8]]); tall = foot - P[8][1][1]; K_ = 1180 / tall
a3 = Image.open(PB + 'lineup3.png').convert('RGB'); m3 = np.asarray(Image.open(PB + 'lineup3_a.png').convert('L').resize(a3.size, Image.LANCZOS)) > 128; S3 = K_ * (art_.width / 4276) / (a3.width / 2400)
def newcomer(lo, hi):
    """one of the two of lineup3, with the black line round him that lies just outside his shape"""
    k = np.zeros_like(m3); k[:, int(lo * a3.width):int(hi * a3.width)] = m3[:, int(lo * a3.width):int(hi * a3.width)]; k = cv2.dilate(k.astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    ys, xs = np.nonzero(k); bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1); f = a3.crop(bb).convert('RGBA'); f.putalpha(Image.fromarray(k).crop(bb)); return f.resize((round(f.width * S3), round(f.height * S3)), Image.LANCZOS), (int((lo + hi) / 2 * a3.width) - bb[0]) * S3
NEW = {4: newcomer(0, .5), 7: newcomer(.5, 1)}
im = Image.new('RGB', (SW, H), WH); d = ImageDraw.Draw(im)
# ---- the wall: it measures loudness, by eye
L = ['SILENT', 'POLITE', 'A LIBRARY', 'MEDIUM', 'CHIPS', 'A SHIRT', 'VERY', 'TOO LOUD']; FT = 182
for k, t in enumerate(L, 1):
    y = F - k * FT; d.line((0, y, SW, y), fill=K, width=6 if k % 2 == 0 else 3)
    d.text((165, y - 8), t, font=BANG(52), fill=R if k == 8 else K, anchor='ls'); d.text((SW - 165, y - 8), t, font=BANG(52), fill=R if k == 8 else K, anchor='rs')
    for x0 in (0, SW - 120, W - 60): d.line((x0, y + FT // 2, x0 + 120, y + FT // 2), fill=K, width=3)
d.rectangle((0, F, SW, H), fill=K); fl = dots((SW, H - F), step=20, r=5, col=(70, 70, 70)); im.paste(fl, (0, F), fl); d.line((0, F, SW, F), fill=WH, width=6)
X = [520, 880, 1200, 1545, 1893, 2370, 2725, 3075, 3415]
for i, ((f, bb), c, x) in enumerate(zip(P, C, X)):
    if i in NEW: f = NEW[i][0]; im.paste(f, (int(x - f.width / 2), F + 10 - f.height), f); continue
    f = f.resize((round(f.width * K_), round(f.height * K_)), Image.LANCZOS); off = (bb[0] - c) * K_; im.paste(f, (int(x + off), int(F + 10 - (foot - bb[1]) * K_)), f)
sx = X[8] + 288      # the words on the sack, lettered by hand: the render's own fill in
d.ellipse((sx - 118, F - 215, sx + 118, F - 28), fill=WH); d.text((sx, F - 158), 'NOT', font=CB(76), fill=K, anchor='mm'); d.text((sx, F - 82), 'MINE', font=CB(76), fill=K, anchor='mm')
# ---- the glass, and the two behind it
g = (2300, 440, 4110, 1010); w3 = Image.open(PB + 'window3.png').convert('RGB'); h3 = 640; w3 = w3.resize((round(w3.width * h3 / w3.height), h3), Image.LANCZOS); d.rectangle(g, fill=K); im.paste(w3.crop((8, h3 - (g[3] - g[1]), w3.width - 8, h3)), (int((g[0] + g[2] - w3.width) / 2) + 8, g[1]))
d.rectangle(g, outline=K, width=16); d.rectangle((g[0] - 26, g[1] - 26, g[2] + 26, g[3] + 26), outline=K, width=10); d.rectangle((g[0] - 60, g[3] + 20, g[2] + 60, g[3] + 34), fill=K)
def says(r, t, tip):
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2; v = np.array([cy - tip[1], tip[0] - cx], float); v *= 34 / np.linalg.norm(v); d.polygon([(cx - v[0], cy - v[1]), tip, (cx + v[0], cy + v[1])], fill=WH); d.ellipse(r, fill=WH); d.multiline_text((cx, cy), t, font=CB(50), fill=K, anchor='mm', align='center', spacing=10)
says((2340, 520, 2670, 730), 'NUMBER 6.\nNO.', (2850, 690)); says((3690, 520, 4070, 730), 'NUMBER 8.\nLOVE THE TIE.', (3490, 640))
# ---- the cricket, very small
import json
c7 = Image.open(plan.M + '/print-art/chapter-7/29c.png').convert('RGB'); cr = c7.crop((740, 520, 3080, 2360)); q = np.asarray(cr).astype(int); g = q.sum(2)
box_ = (3905, 2300, 4110, 2466); cw, ch = box_[2] - box_[0], box_[3] - box_[1]; cr = cr.resize((cw, int(cr.height * cw / cr.width)), Image.LANCZOS)
# he gets a small picture of his own, on a stand, so that somebody can see him
d.rectangle((box_[0] - 8, F - 300, box_[2] + 8, F - 300 + cr.height + 16), fill=K); im.paste(cr, (box_[0], F - 292)); by = F - 300 + cr.height + 16; d.rectangle((4000, by, 4016, F + 6), fill=K); d.rectangle((3950, F - 14, 4066, F + 6), fill=K)
for i, x in enumerate(X + [4008]):
    r = (x - 80, F + 50, x + 80, F + 190); d.rectangle(r, fill=WH, outline=K, width=8); d.text((x, F + 122), str(i + 1), font=BANG(104), fill=R if i == 9 else K, anchor='mm')
title(im, 'THE LINE-UP', 760, 330, 230, rot=-3)
d.text((SW - 165, 215), 'CRANBERRY HILLS POLICE DEPT.', font=BANG(80), fill=K, anchor='rm'); d.text((SW - 165, 302), 'Which of these people looks the loudest? Take your time.', font=CI(46), fill=K, anchor='rm'); d.text((SW - 165, 362), 'Number 10 is not asleep. That is his picture.', font=CI(46), fill=K, anchor='rm')
im.crop((0, 0, W, H)).save(plan.BOOK + '/pages/lineup1.png', dpi=(300, 300), optimize=True); im.crop((W, 0, SW, H)).save(plan.BOOK + '/pages/lineup2.png', dpi=(300, 300), optimize=True); im.resize((SW // 3, H // 3)).save('/tmp/lineup.png'); print('lineup1 lineup2')

# ---- page 128: the four who looked loud, on the same wall (Ken, December 29: two of them had to leave the line-up, and the page was blank)
im = Image.new('RGB', (W, H), WH); d = ImageDraw.Draw(im); F = 1990; FT = 160; S = 1.06
for k, t in enumerate(L, 1):
    y = F - k * FT; d.line((0, y, W, y), fill=K, width=6 if k % 2 == 0 else 3); d.text((165, y - 8), t, font=BANG(50), fill=R if k == 8 else K, anchor='ls')
    for x0 in (0, W - 120): d.line((x0, y + FT // 2, x0 + 120, y + FT // 2), fill=K, width=3)
d.rectangle((0, F, W, H), fill=K); im.paste(dots((W, H - F), step=20, r=5, col=(70, 70, 70)), (0, F), dots((W, H - F), step=20, r=5, col=(70, 70, 70))); d.line((0, F, W, F), fill=WH, width=6)
WHO = [(4, 'THE QUIET ONE', "Hadn't said anything.", '"I haven\'t said anything."'), (5, 'THE SHIRT', 'A shirt. It was loud.', '"Hi there!"'), (6, 'THE BREAD', 'It sounded crusty.', '"It\'s just bread."'), (7, 'THE ELBOWS', "A drummer's, by the look of them.", 'Nothing. Nobody asked.')]
for (i, *_), x in zip(WHO, (590, 965, 1370, 1735)):
    f, bb = P[i]; q = K_ * S; f = f.resize((round(f.width * q), round(f.height * q)), Image.LANCZOS); im.paste(f, (int(x + (bb[0] - C[i]) * q), int(F + 10 - (foot - bb[1]) * q)), f)
title(im, 'THEY LOOKED LOUD', W / 2, 330, 235, rot=-2); d.text((W / 2, 545), 'Nobody complained about these four. Shrimp Detective went by looks.', font=CI(58), fill=K, anchor='mm')
g = 24; cw_, ch_ = (W - 330 - g) // 2, 352
for j, (_, n, ev, said) in enumerate(WHO):
    x, y = 165 + (j % 2) * (cw_ + g), 2060 + (j // 2) * (ch_ + g); d.rectangle((x, y, x + cw_, y + ch_), fill=WH, outline=K, width=8); d.text((x + 34, y + 22), n, font=BANG(84), fill=R)
    for lab, t, yy in (('EVIDENCE', ev, y + 132), ('HE SAID', said, y + 238)):
        d.text((x + 34, yy), lab, font=BANG(42), fill=K); s_ = 46
        while d.textlength(t, font=CB(s_)) > cw_ - 64: s_ -= 1
        d.text((x + 34, yy + 44), t, font=CB(s_), fill=K)
im.save(plan.BOOK + '/pages/loud.png', dpi=(300, 300), optimize=True); print('loud')
