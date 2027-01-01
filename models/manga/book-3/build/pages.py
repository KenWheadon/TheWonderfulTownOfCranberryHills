"""pages.py [KEY ..] : draws Volume 3's pages around the chapters into ../pages/. All page numbers come from plan.py.
First draft: every picture is cut from the rough pages of chapters 13 to 18, nothing is rendered for this book yet, and every joke is a draft for Ken.
The style and the helpers are Volume 2's and Volume 1's (../../book/build/design.py). Needs pillow, numpy, qrcode, pikepdf."""
import sys, os, math, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../../book/build']
from design import *
from PIL import ImageFilter
import plan
from plan import PAGE, CH, CHAPTERS
OUT3 = plan.BOOK + '/pages/'; S0, S1, T0, T1 = 150, W - 150, 150, H - 150      # the safe area
GREY = (150, 150, 150); DO = {}
def page(f): DO[f.__name__.strip('_')] = f; return f
def save(im, key): im.convert('RGB').save(OUT3 + key + '.png', dpi=(300, 300), optimize=True); print(key)
def src(name):
    """'13/35' is page 35 of chapter 13"""
    n, p = name.split('/'); return Image.open(f"{plan.home(CH[int(n)])}/{p}.png").convert('RGB')
def fit(text, fnt, width, start, low=20):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); s = start
    while s > low and d.textlength(text, font=fnt(s)) > width: s -= 2
    return fnt(s)
def crop(name, cx, cy, w, size, plain=None):
    """a cut from an inked picture: centre and width as shares of the picture's width, to an exact size. plain: a box, in the same shares, painted over in the colour of its corner: the tail of a balloon on a flat ground"""
    a = src(name)
    if plain: q = tuple(int(v * a.width) for v in plain); a.paste(a.getpixel(q[:2]), (min(q[0], q[2]), min(q[1], q[3]), max(q[0], q[2]), max(q[1], q[3])))
    ww = w * a.width; hh = ww * size[1] / size[0]; x = cx * a.width - ww / 2; y = cy * a.height - hh / 2
    x = min(max(x, 0), max(a.width - ww, 0)); y = min(max(y, 0), max(a.height - hh, 0)); return a.crop((int(x), int(y), int(x + ww), int(y + hh))).resize(size, Image.LANCZOS)
def cover_fit(a, size, fx=.5, fy=.5):
    s = max(size[0] / a.width, size[1] / a.height); a = a.resize((math.ceil(a.width * s), math.ceil(a.height * s)), Image.LANCZOS)
    x = int(min(max(a.width * fx - size[0] / 2, 0), a.width - size[0])); y = int(min(max(a.height * fy - size[1] / 2, 0), a.height - size[1])); return a.crop((x, y, x + size[0], y + size[1]))
def pic(im, a, r, w=10): im.paste(a, (r[0], r[1])); ImageDraw.Draw(im).rectangle((r[0], r[1], r[0] + a.width, r[1] + a.height), outline=K, width=w)
def put(im, L, cx, cy): im.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L)
def strip(im, text, cx, cy, size, rot, fill=R, col=WH, pad=(46, 22)):
    fnt = BANG(size); bb = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), text, font=fnt, anchor='mm')
    L = Image.new('RGBA', (bb[2] - bb[0] + 2 * pad[0] + 20, bb[3] - bb[1] + 2 * pad[1] + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.rectangle((10, 10, L.width - 10, L.height - 10), fill=fill, outline=K, width=8)
    d.text((L.width / 2, L.height / 2 + 2), text, font=fnt, fill=col, anchor='mm'); put(im, L.rotate(rot, resample=Image.BICUBIC, expand=True), cx, cy)
def dash(d, r, w=6, on=34, off=22, col=K):
    x0, y0, x1, y1 = r
    for x in range(int(x0), int(x1), on + off): d.line((x, y0, min(x + on, x1), y0), fill=col, width=w); d.line((x, y1, min(x + on, x1), y1), fill=col, width=w)
    for y in range(int(y0), int(y1), on + off): d.line((x0, y, x0, min(y + on, y1)), fill=col, width=w); d.line((x1, y, x1, min(y + on, y1)), fill=col, width=w)
def held(im, r, big, small=''):
    """a marked gap: white, a dashed edge, a light dot screen, and what it waits for"""
    d = ImageDraw.Draw(im); d.rectangle(r, fill=WH); q = dots((int(r[2] - r[0]), int(r[3] - r[1])), step=26, r=3, col=(205, 205, 205)); im.paste(q, (int(r[0]), int(r[1])), q); dash(d, r)
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2; f1 = fit(big, BANG, r[2] - r[0] - 60, 74); d.text((cx, cy - (26 if small else 0)), big, font=f1, fill=GREY, anchor='mm', stroke_width=8, stroke_fill=WH)
    if small: d.text((cx, cy + 44), small, font=fit(small, CB, r[2] - r[0] - 60, 42), fill=(110, 110, 110), anchor='mm', stroke_width=8, stroke_fill=WH)

# ---------------------------------------------------------------- 1. title: the house husband takes aim with his feather duster
ART = plan.BOOK + '/print-art/'      # inked pictures made for this book by book_panels.py, with a mask of who is in front: ID.png, ID_who.png (0 nobody, 128 the town, 255 Shrimp Detective)
def art(id):
    a = Image.open(ART + id + '.png').convert('RGB'); m = Image.open(ART + id + '_who.png').convert('L').resize(a.size); return a, m
def rays(size, c, n, share, seed, r0, r1, col, bg):
    """wedges that meet in c: speed lines. They start between r0 and r1 from it"""
    import random
    q = random.Random(seed); im = Image.new('RGB', (size[0], size[1]), bg); d = ImageDraw.Draw(im); far = 2 * max(size)
    for i in range(n):
        a = 2 * math.pi * (i + q.uniform(-.3, .3)) / n; w = 2 * math.pi / n * share * q.uniform(.35, 1.3) / 2; r = q.uniform(r0, r1); d.polygon([(c[0] + r * math.cos(a), c[1] + r * math.sin(a)), (c[0] + far * math.cos(a - w), c[1] + far * math.sin(a - w)), (c[0] + far * math.cos(a + w), c[1] + far * math.sin(a + w))], fill=col)
    return im
@page
def title_():
    a, m = art('husband'); c = (W // 2, int(H * .5 + .08 * W))
    im = rays((W, H), c, 150, .42, 7, 760, 1250, WH, K); d = ImageDraw.Draw(im)
    for r, col in ((790, WH), (752, K), (735, WH)): d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=col)
    mk = Image.new('L', (W, H), 0); ImageDraw.Draw(mk).ellipse((c[0] - 735, c[1] - 735, c[0] + 735, c[1] + 735), fill=255); q = Image.new('RGB', (W, H), WH); sc = dots((W, H), step=20, r=5, col=R); q.paste(sc, (0, 0), sc); im.paste(q, (0, 0), mk)      # daylight, in red dots, so that his white coat stands out
    halo = m.point(lambda v: 255 if v > 60 else 0).filter(ImageFilter.MaxFilter(17)); im.paste(WH, (0, 0), halo); im.paste(a, (0, 0), m.point(lambda v: 255 if v > 60 else 0))
    title(im, 'SHRIMP', W / 2 - 60, 2280, 330, rot=-4); title(im, 'DETECTIVE', W / 2 + 20, 2560, 330, rot=-4)
    strip(im, 'HOUSE HUSBAND.', W / 2, 2760, 84, rot=-4)
    box(im, (S0 + 330, 2822, S1 - 330, 2922), w=10); d = ImageDraw.Draw(im); d.text((W / 2, 2874), 'VOLUME 3  ·  BY KEN WHEADON', font=BANG(74), fill=K, anchor='mm'); save(im, 'title')

# ---------------------------------------------------------------- 2. copyright, on a parking ticket
@page
def copyright_():
    im = blank(); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 470), fill=K); hd = dots((W, 470), step=16, r=4, col=(70, 70, 70)); im.paste(hd, (0, 0), hd)
    d.text((W / 2, 235), 'PARKING TICKET', font=BANG(170), fill=WH, anchor='mm'); d.text((W / 2, 372), 'CRANBERRY HILLS POLICE DEPT.  ·  FORM 13  ·  NO PARKING', font=CB(50), fill=WH, anchor='mm'); d.rectangle((0, 462, W, 478), fill=R); X0, X1 = 170, W - 170; m = 1240
    def cell(x0, y0, x1, y1, lab, text, f=CB(45), lead=1.27):
        d.rectangle((x0, y0, x1, y1), outline=K, width=5); d.text((x0 + 26, y0 + 18), lab, font=BANG(48), fill=R); y = para(im, text, x0 + 26, y0 + 80, x1 - x0 - 52, f, lead=lead)
        if y > y1 - 8: print('   ! cell overfull', lab, y, y1)
    d.rectangle((m, 540, X1, 1290), outline=K, width=5)
    cell(X0, 540, m, 740, 'VEHICLE', 'Shrimp Detective. Volume 3. First edition.'); cell(X0, 740, m, 930, 'DRIVER', '© 2027 Ken Wheadon. All rights reserved.')
    cell(X0, 930, m, 1290, 'WHO OWNS THE NAMES', 'The Wonderful Town of Cranberry Hills, Shrimp Detective, and all characters, names and designs in this book are trademarks of Ken Wheadon.')
    ph = Image.new('RGB', (610, 660), WH); e = ImageDraw.Draw(ph); ph.paste(crop('13/02', .57, .45, .52, (540, 500)), (35, 35)); e.rectangle((35, 35, 575, 535), outline=K, width=6); e.rectangle((0, 0, 609, 659), outline=K, width=8); e.text((305, 598), 'EXHIBIT C: PARKED', font=BANG(58), fill=K, anchor='mm')
    put(im, ph.convert('RGBA').rotate(3, resample=Image.BICUBIC, expand=True), 1606, 915); y = 1290; d.rectangle((X0, y, X1, y + 130), outline=K, width=5); d.text((X0 + 26, y + 65), 'PARKED', font=BANG(48), fill=R, anchor='lm')
    for i, (t, on) in enumerate([('badly', 0), ('on fire', 0), ('twice', 0), ('in your hands', 1)]):
        x = 480 + i * 345; d.rectangle((x, y + 42, x + 46, y + 88), outline=K, width=6); d.text((x + 66, y + 65), t, font=CB(44), fill=K, anchor='lm')
        if on: d.line((x + 6, y + 60, x + 22, y + 84, x + 62, y + 26), fill=R, width=13, joint='curve')
    cell(X0, 1420, X1, 1640, 'WARNING', 'No part of this book may be copied, stored or shared in any form without written permission from the author, except for short quotes in a review.')
    cell(X0, 1640, X1, 1850, 'STATEMENT', 'This is a work of fiction. Any resemblance to a real parking space is a coincidence. Any resemblance to real shrimp is still a crime.', CI(46))
    cell(X0, 1850, X1, 2200, 'ALSO AT THE SCENE', 'Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217. Human models: MakeHuman community (CC0). Scenery and props: Poly Haven (CC0). Lettering: Comic Neue, Bangers and Dela Gothic One (SIL Open Font License). Brand names in the jokes belong to their owners, who have not endorsed this book.', CB(38))
    cell(X0, 2200, X1, 2400, 'FINE', 'Fine.', CI(46)); d.text((X1 - 30, 2350), 'PAY HERE: ONE COIN.', font=CI(40), fill=K, anchor='rm')
    # Ken's dedication (December 31, 2026), nearly word for word as he wrote it: its own quiet box, away from the jokes
    r = (X0, 2450, X1, 2915); d.rectangle(r, fill=WH, outline=K, width=6); d.rectangle((r[0] + 14, r[1] + 14, r[2] - 14, r[3] - 14), outline=R, width=3); d.text((W / 2, 2532), 'FOR JESSY-JEAN KAFKA', font=BANG(92), fill=R, anchor='mm')
    y = para(im, 'My loving and caring partner and best friend, who takes care of me in so many ways and has filled my life with joy, laughter and so much love.', X0 + 130, 2612, X1 - X0 - 260, CB(58), lead=1.3, align='center')
    if y > r[3] - 14: print('   ! dedication overfull', y)
    save(im, 'copyright')

# ---------------------------------------------------------------- 3. contents
@page
def contents():
    im = ging(); d = ImageDraw.Draw(im); title(im, 'EVEN MORE CASE FILES', W / 2, 340, 215, rot=-2); gx, gy = 36, 40; cw = (S1 - S0 - 40 - 2 * gx) // 3; ch = 985; x0, y0 = S0 + 20, 560
    A = {13: (.5, .56, .74), 14: (.5, .555, .74), 15: (.36, .55, .66), 16: (.52, .58, .72), 17: (.405, .546, .78), 18: (.5, .55, .76)}
    for i, c in enumerate(CHAPTERS[:6]):
        x, y = x0 + (i % 3) * (cw + gx), y0 + (i // 3) * (ch + gy); box(im, (x, y, x + cw, y + ch), w=12); im.paste(crop(f"{c['n']}/00", *A[c['n']], (cw - 12, 700)), (x + 6, y + 6)); d.line((x, y + 706, x + cw, y + 706), fill=K, width=10)
        t = c['title'].upper(); d.text((x + cw / 2, y + 760), f"CASE {c['n']}", font=CB(40), fill=K, anchor='mm'); d.text((x + cw / 2, y + 836), t, font=fit(t, BANG, cw - 76, 98), fill=R, anchor='mm'); d.text((x + cw / 2, y + 922), f"PAGE {c['start']}", font=CB(50), fill=K, anchor='mm')
    box(im, (S0 + 20, 2606, S1 - 20, 2860), w=12); d.text((W / 2, 2660), 'OTHER EVIDENCE', font=BANG(66), fill=R, anchor='mm')
    for i, s in enumerate((f"BONUS COMIC, {CH['bonus']['title'].upper()}: PAGE {CH['bonus']['start']}.  TALLY: PAGE {PAGE['tally']}.", f"NEIGHBORS: PAGE {PAGE['res1']}.  THE LINE-UP: PAGE {PAGE['lineup1']}.", f"CASE REPORTS: PAGE {PAGE['case1']}.  STRANGE NOISES: PAGE {PAGE['sfx1']}.")): d.text((W / 2, 2724 + 48 * i), s, font=CB(42), fill=K, anchor='mm')
    save(im, 'contents')

# ---------------------------------------------------------------- 4. splash: the town in front of his house
@page
def splash():
    im = ging(); a, m = art('welcome'); sk = m.point(lambda v: 255 if v == 0 else 0); b = rays((W, 2170), (W // 2, 1100), 44, 1., 3, 0, 1, R, WH); a.paste(b, (0, 0), sk); im.paste(a, (0, 0)); d = ImageDraw.Draw(im); d.rectangle((0, 2160, W, 2182), fill=K)
    title(im, 'WELCOME HOME TO', W / 2, 2325, 160, rot=-2); title(im, 'CRANBERRY HILLS', W / 2, 2560, 270, rot=-2); box(im, (470, 2765, W - 470, 2885), w=10); d.text((W / 2, 2826), 'PLEASE WIPE YOUR FEET.', font=CB(70), fill=K, anchor='mm'); save(im, 'splash')

# ---------------------------------------------------------------- case reports
CASES = {
 13: dict(art=('13/21', .60, .71, .33), crime='Arson. The victim did it to himself.', suspects='One man, on fire. He wanted the closest spot.', result='Four crabs and an eel. The man is at work.', note='He drove inside?', stamp='PARKED'),
 14: dict(art=('14/33', .5, .46, .56), crime='Seven stolen bullets. One expired permit.', suspects='Four frogs. They looked everywhere else.', result='Four frogs, spaghetti once again. It was the gun.', note='He bought a gun at a yard sale?', stamp='WEDNESDAY'),
 15: dict(art=('15/12', .70, .47, .60), crime="All of them, right behind him.", suspects='A man in the window. Trench coat. Shifty eyes.', result='He shot the window. And two witnesses.', note='He never paid the coin.', stamp='TOO DARK'),
 16: dict(art=('16/31', .50, .66, .44), crime='Destruction of private property, by a boy of seven.', suspects='A vase. A vacuum cleaner. A man who was a coat.', result='One burnt roast. One very good dinner.', note='I had seconds.', stamp='LOCAL'),
 17: dict(art=('17/33', .555, .61, .74), plain=(.44, .30, .56, .54), crime='Half a foot.', suspects='Ketchup. One egg. Beans. Spaghetti. The one good man in this town.', result='More spaghetti than anybody needed.', note='He brought it back.', stamp='ON SALE'),
 18: dict(art=('18/47', .5, .52, .56), crime='Moving a cart. Letting another man take the fall.', suspects='It left no footprints. Somebody was breathing.', result='The wind is spaghetti. So is the supermarket.', note='These ropes are comfy.', stamp='IN LOVE')}
def cases(key, ns):
    im = ging(); d = ImageDraw.Draw(im); title(im, 'CASE REPORTS', W / 2, 345, 260, rot=-2); x0, x1 = S0 + 25, S1 - 25; h = 735; aw = 480
    for i, n in enumerate(ns):
        y = 545 + i * (h + 22); k = CASES[n]; box(im, (x0, y, x1, y + h), w=12); im.paste(crop(*k['art'], (aw, h - 12), k.get('plain')), (x0 + 6, y + 6)); d.line((x0 + aw + 10, y, x0 + aw + 10, y + h), fill=K, width=10); X = x0 + aw + 46; ww = x1 - X - 40
        t = f"CASE {n}: {CH[n]['title'].upper()}"; d.text((X, y + 28), t, font=fit(t, BANG, ww, 92), fill=R); yy = y + 142
        for lab, tx in (('CRIME', k['crime']), ('SUSPECTS', k['suspects']), ('RESULT', k['result']), ("CHIEF'S NOTE", k['note'])):
            lw = d.textlength(lab + ':', font=BANG(56)) + 16; d.text((X, yy - 4), lab + ':', font=BANG(56), fill=K); f_ = CB(54); line = ''; xx = X + lw; w_ = ww - lw
            for w in tx.split(' '):
                if d.textlength((line + ' ' + w).strip(), font=f_) > w_: d.text((xx, yy), line, font=f_, fill=K); yy += 66; line = w; xx = X; w_ = ww
                else: line = (line + ' ' + w).strip()
            d.text((xx, yy), line, font=f_, fill=K); yy += 84
        if yy > y + h - 90: print('   ! case text low', n, yy, y + h)
        stamp(im, k['stamp'], x1 - 235, y + h - 95, 92, rot=8)
    save(im, key)
@page
def case1(): cases('case1', [13, 14, 15])
@page
def case2(): cases('case2', [16, 17, 18])

# ---------------------------------------------------------------- tally, counted from the pages
@page
def tally():
    """Turned into spaghetti by him, by the chapter's own page: 13: two cigarettes 11 and 14, four crabs 19, Dry Eye Eel 27. 14: the frogs 27, 28, 29, 31 (dreams do not count).
    15: the train window 23, the ticket inspector 32, the Blind Cyclops 37 (heard, not seen). 16: the vase 9, the vacuum cleaner 13, the coat stand 15, the boy 24 (the three heaps on page 3 are memories). 17, four kinds of groceries: ketchup 9, an egg 15, beans 20 and 21, spaghetti 24, the man with the cart 35. 18: the wind 45 (the beans on page 2 are chapter 17's).
    His shots: 13 seven, 14 four (from a box of 50 that he bought, page 25), 15 seven (page 2 at the manhole, a miss, his reflection four times 23, the inspector 32, the last one 37), 16 four, 17 twenty-four (fourteen of them at the beans, 20 and 21, and seven at the man with the cart, 35), 18 seven (43 and 44; page 2 is a memory), Floppy Business one (the table, page 4) = 54. He only ever fires bullets."""
    rows = [('CIGARETTES', 2), ('CRABS, ONE FAMILY OF', 4), ('EELS WITH DRY EYES', 1), ('YAKUZA FROGS, ONCE AGAIN', 4), ('SUBWAY WINDOWS', 1), ('TICKET INSPECTORS', 1), ('MEN WHO SHARED THEIR LUNCH', 1), ('THINGS IN HIS OWN HOUSE', 3), ('BOYS, AGE SEVEN', 1), ('KINDS OF GROCERIES', 4), ('MEN WHO RETURNED THE CART', 1), ('THE WIND', 1), ('THE TABLE HE WAS SITTING AT', 1)]; tot = sum(v for _, v in rows)
    im = ging(); d = ImageDraw.Draw(im); title(im, 'SPAGHETTI TALLY', W / 2, 345, 250, rot=-2); x0, x1 = S0 + 25, S1 - 25; box(im, (x0, 545, x1, 2180), w=12); d.text((x0 + 50, 578), 'TURNED INTO SPAGHETTI BY SHRIMP, THIS TIME', font=CI(46), fill=K); y = 656; h = 116
    for t, v in rows:
        d.line((x0 + 40, y, x1 - 40, y), fill=(190, 190, 190), width=3); d.text((x0 + 50, y + h / 2), t, font=CB(62), fill=K, anchor='lm'); d.text((x1 - 90, y + h / 2), str(v), font=BANG(104), fill=R, anchor='mm'); rg = np.random.default_rng(v + len(t))
        for i in range(v): x = x0 + 1290 + i * 62; P = [(x + 9 * math.sin(k * .9 + i) + rg.uniform(-2, 2), y + 18 + k * (h - 36) / 14) for k in range(15)]; d.line(P, fill=K, width=22, joint='curve'); d.line(P, fill=R, width=11, joint='curve')
        y += h
    a = (x0, 2215, x0 + 640, 2840); box(im, a, w=12); cx = (a[0] + a[2]) / 2; d.text((cx, 2300), 'SO FAR', font=BANG(92), fill=K, anchor='mm'); d.text((cx, 2535), str(tot), font=BANG(330), fill=R, anchor='mm'); d.text((cx, 2765), 'DREAMS NOT INCLUDED', font=CB(46), fill=K, anchor='mm')
    b = (x0 + 675, 2215, x1, 2840); box(im, b, w=12); L = ['SHOTS FIRED: 54', 'SHOTS THAT WERE BULLETS: 54', 'BULLETS HE PAID FOR: 50. ON THE WAY.', 'PARKING SPACES LEFT: ALL OF THEM', 'CRIMES SEEN ON THE SUBWAY: 0', 'CRIMES ON THE SUBWAY: ALL', 'CHIEFS KIDNAPPED, BY HIS WIFE: 1', 'TEARS, BY A UNICORN: STILL COUNTING', 'HATS HUNG UP: 1. FOR A WHILE.']
    for i, t in enumerate(L): d.text(((b[0] + b[2]) / 2, 2264 + i * 66), t, font=CB(46), fill=R if i == len(L) - 1 else K, anchor='mm')
    save(im, 'tally')

# ---------------------------------------------------------------- residents
RES = [
 [('MR. FINLEY', 'Smoking Gun, Tunnel Vision', 'Is on fire. Says it is quite cozy. The whole street was free. He wanted the closest spot.', 'STILL LATE', ('13/12', .62, .53, .56)),
  ('THE TRACKSUIT CRABS', 'Smoking Gun', 'A family of four. There was no food. Then there was.', 'LUNCH', ('13/21', .34, .33, .44)),
  ('DRY EYE EEL', 'Smoking Gun', 'Reached into his pocket for his eye drops. It could have been a gun.', 'STILL DRY', ('13/26', .37, .23, .42)),
  ('CHIEF EEL', 'Cleaning House, House Arrest', 'Came to dinner and had seconds. He knows what was in it.', "DOESN'T TALK ABOUT IT", ('16/26', .470, .555, .19, (.43, .692, .36, .752))),
  ('THE YAKUZA FROGS', 'Shell Game, Tunnel Vision', 'Had a dream each, seven bullets, and a permit. The permit was good until Tuesday.', "IT'S WEDNESDAY", ('14/07', .50, .53, .92)),
  ('NANA SUPLEX', 'Shell Game, Shelf Life', 'Got a naan from a frog. Buys spaghetti. Only when it is on sale.', 'VERY LIKED', ('14/13', .45, .80, .38))],
 [('THE BLIND CYCLOPS', 'Tunnel Vision', 'Speaks pastrami, and shares it. Had no distribution license.', 'UNLICENSED', ('15/35', .68, .45, .40)),
  ('THE CHEETO CLOWN', 'Tunnel Vision', 'Sat next to everything that happened. Did not stop eating.', 'STILL EATING', ('15/06', .45, .41, .34)),
  ('THE TICKET INSPECTOR', 'Tunnel Vision', 'Can read a sign. Pointed out that this was not the go-kart lane.', 'INTERRUPTED', ('15/31', .575, .265, .34)),
  ("MR. FINLEY'S SON", 'Cleaning House', 'Seven. Owned a ball and a red tie.', "WE DON'T TALK ABOUT IT", ('16/20', .30, .405, .32)),
  ('THE MAN WITH THE CART', 'Shelf Life', 'Returned it. Was shot for it. It was the wind.', 'HE DID RETURN IT', ('17/31', .555, .535, .33)),
  ('SALANDRA', 'Cleaning House, Shelf Life, House Arrest', 'Married a husband. Kidnapped a chief to get her detective back.', 'KEEP SHOOTING', ('18/22', .20, .40, .36))]]
def residents(key, head, L):
    im = ging(); d = ImageDraw.Draw(im); title(im, head, W / 2, 340, 230, rot=-2); x0, x1 = S0 + 40, S1 - 40; h = 362; aw = 352
    for i, (n, seen, tx, st, a) in enumerate(L):
        y = 532 + i * (h + 17); box(im, (x0, y, x1, y + h), w=10); im.paste(crop(*a[:4], (aw, h - 12), *a[4:]), (x0 + 6, y + 6)); d.line((x0 + aw + 9, y, x0 + aw + 9, y + h), fill=K, width=9); X = x0 + aw + 44
        d.text((X, y + 24), n, font=BANG(72), fill=R); d.text((X, y + 112), 'SEEN IN: ' + seen, font=CI(36), fill=K); yy = para(im, tx, X, y + 164, x1 - X - 30, CB(44), lead=1.22); d.text((X, y + h - 62), 'STATUS: ' + st, font=CB(40), fill=R)
        if yy > y + h - 64: print('   ! resident text low', n)
    save(im, key)
@page
def res1(): residents('res1', 'THE NEIGHBORS', RES[0])
@page
def res2(): residents('res2', 'MORE NEIGHBORS', RES[1])

# ---------------------------------------------------------------- thank you: dinner is ready
@page
def thanks():
    import qrcode
    im = ging(); d = ImageDraw.Draw(im); title(im, "DINNER'S READY.", W / 2, 350, 250, rot=-3); box(im, (220, 590, 1918, 1290)); para(im, 'Thank you for staying for dinner.', 300, 650, 1538, BANG(100), fill=R, lead=1.05, align='center')
    para(im, 'The people in this book have been in trouble before, in short animated films. Scan the code and watch them do it.', 330, 850, 1478, CB(74), lead=1.32, align='center')
    q = qrcode.QRCode(border=2, box_size=20, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data('https://youtube.com/playlist?list=PLNmQumVO6xuE'); q.make(fit=True); qi = q.make_image(fill_color='black', back_color='white').convert('RGB').resize((640, 640), Image.NEAREST)
    box(im, (709, 1360, 1429, 2080), w=12); im.paste(qi, (749, 1400)); d.text((W / 2, 2140), 'THE FILMS: YOUTUBE PLAYLIST', font=BANG(70), fill=K, anchor='mm', stroke_width=10, stroke_fill=WH)
    for i, (a, t) in enumerate([(('13/28', .64, .27, .46), 'EEL'), (('14/33', .80, .545, .27), 'FROG'), (('16/24', .66, .67, .46), 'LOCAL')]):
        x = S0 + 40 + i * 610; pic(im, crop(*a, (540, 500)), (x, 2220)); box(im, (x, 2720, x + 540, 2830), w=10); d.text((x + 270, 2777), 'LEFTOVERS: ' + t, font=fit('LEFTOVERS: ' + t, BANG, 500, 62), fill=R, anchor='mm')
    save(im, 'thanks')

# ---------------------------------------------------------------- strange noises
NOISE = [
 [('ブロロロ', 'BURORORO', 'A go-kart that cannot find a space.', 2), ('シーン', 'SHIIN', 'Nothing. The sound of an empty street.', 1), ('スッ', 'SU', 'A bullet, just passing through a cigarette.', 4), ('ギロッ', 'GIRO', 'One look at four hungry crabs.', 3), ('ゴソゴソ', 'GOSO GOSO', 'An eel, looking for something in his jacket.', 5),
  ('ニュル', 'NYURU', 'A tongue, going to work.', 4), ('ソロソロ', 'SORO SORO', 'Four frogs, on tiptoe.', 3), ('ゴゴゴ', 'GO GO GO', 'A man with an empty gun, looking very sure.', 3), ('チャッ', 'CHA', 'Loading bullets. Regular ones.', 1), ('カン カン', 'KAN KAN', 'A ladder, going down to who knows where.', 2), ('ベチャ', 'BECHA', 'Pastrami, landing on a coat.', 4), ('バサッ', 'BASA', 'A coat, landing on the floor. He has more.', 1), ('シャキン', 'SHAKIN', 'A sword, cutting a deck of cards.', 3), ('ズルズル', 'ZURU ZURU', 'A ticket inspector, coming apart.', 4), ('ハァ', 'HAA', 'He got away again.', 0), ('グー', 'GUU', 'Solving a case with his eyes shut.', 1), ('パタパタ', 'PATA PATA', 'A feather duster. So far, so good.', 1)],
 [('ジッ', 'JI', 'Hiding the gun in the cookies.', 2), ('チラッ', 'CHIRA', 'Looking at the rug.', 3), ('ガシッ', 'GASHI', 'Grabbing the broom.', 2), ('ジーッ', 'JIII', 'A vacuum cleaner, looking at you.', 5), ('プーン', 'PUUN', 'A fly, landing on the wrong man.', 4), ('ホカホカ', 'HOKA HOKA', 'Fresh, hot spaghetti. It was a coat.', 4), ('ジュー', 'JUU', 'Dinner.', 0), ('テクテク', 'TEKU TEKU', 'A boy of seven, loitering.', 1), ('プスプス', 'PUSU PUSU', 'The same dinner, later.', 2), ('キラキラ', 'KIRA KIRA', 'It is local.', 5), ('ダラダラ', 'DARA DARA', 'Sweat. He knows what was for dinner.', 3), ('ギクッ', 'GIKU', 'So does the Chief.', 4),
  ('ドサッ', 'DOSA', 'A robber, arriving for dinner.', 0), ('ギュッ', 'GYU', 'A hand, finding a gun among the cookies.', 3), ('ジャキッ', 'JAKI', 'A gun, coming out of a cookie jar. With a cookie.', 5), ('ポツン', 'POTSUN', 'One noodle, alone on a plate. Family size.', 4), ('ダラーン', 'DARAAN', 'A noodle, hanging. It is supposed to.', 3)]]
def noise_pages():
    o = {}
    for c in CHAPTERS:
        for m in re.finditer(r"^\s*'(\d+)[a-z]?':(.*)$", open(f"{plan.M}/source/film{c['src']}/letters.py", encoding='utf8').read(), re.M):
            for j in re.findall(r"jp\(\([^)]*\),\s*'([^']+)'", m[2]): o.setdefault(j, c['start'] + int(m[1]))
    return o
def noises(key, head, L, foot):
    im = ging(); d = ImageDraw.Draw(im); title(im, head, W / 2, 340, 250, rot=-2); x0, x1 = S0 + 45, S1 - 45; h = min(174, (2806 - 532) // len(L) - 14); k_ = h / 174; bw = 535; at = noise_pages()
    miss = [j for j in at if j not in {x[0] for q in NOISE for x in q} | {'！', '!?', '・・・'}]
    if miss: print('   ! sounds that are not in the guide:', miss)
    for i, (j, ro, tx, v) in enumerate(L):
        y = 532 + i * (h + 14); box(im, (x0, y, x1, y + h), w=8); d.rectangle((x0, y, x0 + bw, y + h), fill=K); d.text((x0 + bw / 2, y + h / 2), j, font=fit(j, DELA, bw - 60, min(104, h - 60)), fill=WH, anchor='mm'); X = x0 + bw + 34
        d.text((X, y + 20 * k_), ro, font=BANG(int(22 + 46 * k_)), fill=R); d.text((x1 - 30, y + 44), f'PAGE {at[j]}', font=CI(38), fill=K, anchor='rm'); d.text((X, y + h * .557), tx, font=fit(tx, CB, x1 - X - 24, 42), fill=K); w = 40; xs = x1 - 210 - 5 * (w + 8)
        for k in range(5): hh = 14 + k * 9; yb = y + min(66, h * .49); d.rectangle((xs + k * (w + 8), yb - hh, xs + k * (w + 8) + w, yb), fill=R if k < v else WH, outline=K, width=4)
    d.text((W / 2, 2848), foot, font=CB(44), fill=K, anchor='mm', stroke_width=12, stroke_fill=WH); save(im, key)
@page
def sfx1(): noises('sfx1', 'STRANGE NOISES', NOISE[0], 'THE BARS SHOW HOW STRANGE IT IS.')
@page
def sfx2(): noises('sfx2', 'NOISES AT HOME', NOISE[1], 'NO BARS MEANS IT IS NORMAL HERE.')

# ---------------------------------------------------------------- the teaser: Volume 4 (Ken, January 1, 2027): the house is empty, the wallets are empty, the money is in burgers, and burgers are at an all-time low. The words are a draft
def chart_line(im, off):
    """the price of a burger, over both pages: up, up, and then to the floor. off: 0 on the left page, W on the right one"""
    Q = [(-20, 2700), (210, 2610), (330, 2660), (560, 2490), (690, 2560), (930, 2370), (1080, 2450), (1330, 2270), (1470, 2340), (1760, 2190), (1900, 2290), (W + 60, 2130), (W + 190, 2330), (W + 270, 2260), (W + 440, 2640), (W + 2 * 2138, 2640)]
    L = Image.new('RGBA', (2 * W, 2 * H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); q = [(2 * (x - off), 2 * y) for x, y in Q]
    for c, w in ((K, 92), (R, 52)):
        d.line(q, fill=c, width=w, joint='curve'); [d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=c) for x, y in q]
    L = L.resize((W, H), Image.LANCZOS); im.paste(L, (0, 0), L)
def night():
    im = blank(K); sc = dots((W, H), step=22, r=4, col=(60, 60, 60)); im.paste(sc, (0, 0), sc); return im
def shot(im, id, r, t, top=0):
    """a picture in a white frame, and its words in the lower left corner, or in the upper right one"""
    x, y, w, h = r; d = ImageDraw.Draw(im); im.paste(ImageOps.fit(Image.open(ART + id + '.png').convert('RGB'), (w, h), Image.LANCZOS), (x, y)); d.rectangle((x - 8, y - 8, x + w + 8, y + h + 8), outline=WH, width=10)
    f = fit(t, CI, w - 130, 62); tw = d.textlength(t, font=f); q = (x + w - tw - 96, y + 26) if top else (x + 26, y + h - 122); d.rectangle((*q, q[0] + tw + 70, q[1] + 96), fill=WH, outline=K, width=8); d.text((q[0] + 35 + tw / 2, q[1] + 49), t, font=f, fill=K, anchor='mm')
@page
def teaser1():
    im = night(); d = ImageDraw.Draw(im); d.text((W / 2, 270), 'NEXT TIME IN CRANBERRY HILLS', font=BANG(110), fill=R, anchor='mm')
    shot(im, 'tz_room', (209, 400, 1720, 800), 'THE HOUSE IS EMPTY.', 1); shot(im, 'tz_wallet', (209, 1246, 837, 790), 'SO ARE THE WALLETS.'); shot(im, 'tz_burger', (1092, 1246, 837, 790), 'THE MONEY IS IN BURGERS.')
    chart_line(im, 0); d = ImageDraw.Draw(im); d.text((1929, 2640), 'THE PRICE OF A BURGER', font=BANG(84), fill=WH, anchor='rm'); save(im, 'teaser1')
@page
def teaser2():
    im = night(); d = ImageDraw.Draw(im); d.text((W / 2, 300), 'Burgers are at an all-time low.', font=CB(84), fill=WH, anchor='mm')
    for i, t in enumerate(['HOW DO THEY SCRAPE BACK', 'FROM THE BOTTOM?']): d.text((W / 2, 480 + i * 215), t, font=fit(t, BANG, 1740, 215), fill=R, anchor='mm')
    chart_line(im, W); a = Image.open(ART + 'tz_s.png').convert('RGBA'); k = 1760 / a.height; a = a.resize((round(a.width * k), 1760), Image.LANCZOS); im.paste(a, (1240 - a.width // 2, 2618 - a.height), a)
    d = ImageDraw.Draw(im); d.rectangle((452, 2614, W, 2660), fill=K); d.line((440, 2640, W, 2640), fill=R, width=26); d.text((520, 2545), '$0.00', font=BANG(120), fill=WH, anchor='lm', stroke_width=10, stroke_fill=K)
    d.text((W / 2, 2732), 'SHRIMP DETECTIVE WILL RETURN.', font=BANG(108), fill=R, anchor='mm'); d.text((W / 2, 2826), 'His money might not.', font=CB(66), fill=WH, anchor='mm'); save(im, 'teaser2')

if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    os.makedirs(OUT3, exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        for f in [ex.submit(DO[k]) for k in sys.argv[1:] or DO]: f.result()
