"""pages.py [KEY ..] : draws Volume 2's pages around the chapters into ../pages/. All page numbers come from plan.py.
The style is Volume 1's (../../book/build/design.py): gingham, Bangers, white boxes, ink and red. Every joke here is a draft for Ken.
Needs pillow, numpy, qrcode. The pictures come from ../../print-art/ (chapters 7 and 8) and ../print-art/ (made for this book, see book_panels.py)."""
import sys, os, math, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../../book/build']
from design import *
import plan
from plan import PAGE, CH, CHAPTERS, BOOK as B2
OUT2 = B2 + '/pages/'; PA = plan.M + '/print-art/'; PB = B2 + '/print-art/'
S0, S1, T0, T1 = 150, W - 150, 150, H - 150      # the safe area
GREY = (150, 150, 150); DO = {}
def page(f): DO[f.__name__.replace('_', '-')] = f; return f
def save(im, key): im.convert('RGB').save(OUT2 + key + '.png', dpi=(300, 300), optimize=True); print(key)

# ---------------------------------------------------------------- helpers
def fit(text, fnt, width, start, low=20):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); s = start
    while s > low and d.textlength(text, font=fnt(s)) > width: s -= 2
    return fnt(s)
def src(name):
    """a picture by name. 'page:joy-ride/12' is a cut from a page of that chapter, for a chapter whose inked pictures are not here yet"""
    if name.startswith('page:'): k, n = name[5:].split('/'); return Image.open(plan.home(next(c for c in CHAPTERS if c['dir'] == k)) + f'/{n}.png').convert('RGB')
    return Image.open((PB if name.startswith('book2/') else PA) + name.replace('book2/', '') + '.png').convert('RGB')
def crop(name, cx, cy, w, size):
    """a cut from an inked picture: centre and width as shares of the picture's width, to an exact size"""
    a = src(name); ww = w * a.width; hh = ww * size[1] / size[0]; x = cx * a.width - ww / 2; y = cy * a.height - hh / 2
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
name = lambda c: c['title'] or f"Chapter {c['n']}"

# ---------------------------------------------------------------- 1. title: he slurps a noodle
@page
def title_():
    im = cover_fit(src('book2/title2'), (W, H)); d = ImageDraw.Draw(im); 
    for j, y in enumerate(range(0, 1010, 14)):      # the wall behind the logo a little darker, fading out
        r = 5.5 * min(1, max(0, (1010 - y) / 350))
        if r > .8: [d.ellipse((x - r, y - r, x + r, y + r), fill=K) for x in range(-(j % 2) * 7, W + 14, 14)]
   
    title(im, 'SHRIMP', W / 2 - 60, 330, 330, rot=-5); title(im, 'DETECTIVE', W / 2 + 40, 640, 330, rot=-5); strip(im, "THERE'S BEEN A COMPLAINT.", W / 2 + 60, 895, 92, rot=-5)
    title(im, 'SLURP!', 1720, 1640, 200, rot=8)
    box(im, (180, 2470, 1090, 2770)); d.text((635, 2550), 'VOLUME 2', font=BANG(120), fill=R, anchor='mm'); d.text((635, 2690), 'BY KEN WHEADON', font=BANG(84), fill=K, anchor='mm')
    t = Image.new('RGBA', (1250, 330), (0, 0, 0, 0)); e = ImageDraw.Draw(t); q = [(60, 0), (1244, 0), (1244, 324), (60, 324), (6, 165)]; e.polygon(q, fill=WH); e.line(q + q[:2], fill=K, width=12); e.ellipse((70, 140, 110, 180), outline=K, width=8)
    e.text((160, 52), 'COMPLAINT', font=BANG(78), fill=R); e.text((590, 66), 'MADE BY:', font=CB(48), fill=K); e.line((160, 262, 1200, 262), fill=K, width=5); put(im, t.resize((820, 216), Image.LANCZOS).rotate(6, resample=Image.BICUBIC, expand=True), 1545, 2620)
    save(im, 'title')

# ---------------------------------------------------------------- 2. copyright, on the town's own complaint form
@page
def copyright_():
    im = blank(); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 470), fill=K); hd = dots((W, 470), step=16, r=4, col=(70, 70, 70)); im.paste(hd, (0, 0), hd)
    d.text((W / 2, 235), 'NOISE COMPLAINT', font=BANG(170), fill=WH, anchor='mm'); d.text((W / 2, 372), 'CRANBERRY HILLS POLICE DEPT.  ·  FORM 400  ·  PRESS HARD', font=CB(50), fill=WH, anchor='mm'); d.rectangle((0, 462, W, 478), fill=R)
    X0, X1 = 170, W - 170; d.rectangle((X0, 540, X1, 2400), outline=K, width=8)
    def cell(x0, y0, x1, y1, lab, text, f=CB(45), lead=1.27):
        d.rectangle((x0, y0, x1, y1), outline=K, width=5); d.text((x0 + 26, y0 + 18), lab, font=BANG(48), fill=R); y = para(im, text, x0 + 26, y0 + 80, x1 - x0 - 52, f, lead=lead)
        if y > y1 - 8: print('   ! copyright cell overfull', lab, y, y1)
    m = 1240
    cell(X0, 540, m, 740, 'WHAT IS IT', 'Shrimp Detective. Volume 2. First edition.'); cell(X0, 740, m, 930, 'WHO MADE IT', '© 2027 Ken Wheadon. All rights reserved.')
    cell(X0, 930, m, 1290, 'WHO OWNS THE NAMES', 'The Wonderful Town of Cranberry Hills, Shrimp Detective, and all characters, names and designs in this book are trademarks of Ken Wheadon.')
    d.rectangle((m, 540, X1, 1290), outline=K, width=5)      # the exhibit, clipped on
    ph = Image.new('RGB', (610, 660), WH); e = ImageDraw.Draw(ph); ph.paste(crop('chapter-7/4b', .52, .55, .80, (540, 500)), (35, 35)); e.rectangle((35, 35, 575, 535), outline=K, width=6); e.rectangle((0, 0, 609, 659), outline=K, width=8); e.text((305, 598), 'EXHIBIT B: BONGOS', font=BANG(58), fill=K, anchor='mm')
    put(im, ph.convert('RGBA').rotate(3, resample=Image.BICUBIC, expand=True), 1606, 915); d.rounded_rectangle((1630, 505, 1680, 640), radius=20, outline=(120, 120, 120), width=10); stamp(im, 'MEDIUM', 1690, 1070, 96, rot=-10)
    y = 1290; d.rectangle((X0, y, X1, y + 130), outline=K, width=5); d.text((X0 + 26, y + 65), 'HOW LOUD', font=BANG(48), fill=R, anchor='lm')
    for i, (t, on) in enumerate([('quiet', 0), ('medium', 0), ('very', 0), ('it is a book', 1)]):
        x = 520 + i * 345; d.rectangle((x, y + 42, x + 46, y + 88), outline=K, width=6); d.text((x + 66, y + 65), t, font=CB(44), fill=K, anchor='lm')
        if on: d.line((x + 6, y + 60, x + 22, y + 84, x + 62, y + 26), fill=R, width=13, joint='curve')
    cell(X0, 1420, X1, 1640, 'WARNING', 'No part of this book may be copied, stored or shared in any form without written permission from the author, except for short quotes in a review.')
    cell(X0, 1640, X1, 1850, 'STATEMENT', 'This is a work of fiction. Any resemblance to a real noise is a coincidence. Any resemblance to real shrimp is still a crime.', CI(46))
    cell(X0, 1850, X1, 2200, 'ALSO AT THE SCENE', 'Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217. Human models: MakeHuman community (CC0). Scenery and props: Poly Haven (CC0). Lettering: Comic Neue, Bangers and Dela Gothic One (SIL Open Font License). Brand names in the jokes belong to their owners, who have not endorsed this book.', CB(38))
    cell(X0, 2200, X1, 2400, 'WHAT SHOULD WE DO ABOUT IT', 'Turn the page.', CI(46)); d.text((X1 - 30, 2350), 'RECEIVED BY: NOBODY. HE WAS OUT.', font=CI(40), fill=K, anchor='rm')
    r = (X0, 2450, X1, 2915); d.rectangle(r, fill=WH, outline=K, width=6); d.rectangle((r[0] + 14, r[1] + 14, r[2] - 14, r[3] - 14), outline=R, width=3); d.text((W / 2, 2526), 'FOR MY DEVELOPMENT TEAM AT WORK', font=BANG(84), fill=R, anchor='mm')      # Ken's dedication (December 29); the names are spelled as he spelled them
    y = para(im, 'You have really helped fuel my creativity, and given me a space to share, to grow, and to experience a lot of joy.', X0 + 90, 2586, X1 - X0 - 180, CB(50), lead=1.24, align='center')
    y = para(im, 'Thank you, Tal, Carlie, Ann, Zainab and Emily.', X0 + 90, y + 16, X1 - X0 - 180, CB(60), fill=R, lead=1.2, align='center')
    y = para(im, 'Also, shout out to Bobby, because he acknowledged me.', X0 + 90, y + 14, X1 - X0 - 180, CI(48), align='center')
    if y > r[3] - 14: print('   ! dedication overfull', y)
    save(im, 'copyright')

# ---------------------------------------------------------------- 3. contents
@page
def contents():
    im = ging(); d = ImageDraw.Draw(im); title(im, 'MORE CASE FILES', W / 2, 340, 250, rot=-2)
    gx, gy = 36, 40; cw = (S1 - S0 - 40 - 2 * gx) // 3; ch = 985; x0, y0 = S0 + 20, 560
    art_ = {7: ('chapter-7/0a', .5, .47, .92), 8: ('chapter-8/14a', .40, .57, .62), 9: ('page:market-price/00', .5, .575, .78), 10: ('page:crime-of-fashion/00', .5, .578, .79), 11: ('page:joy-ride/00', .5, .59, .74), 12: ('page:bench-warrant/00', .52, .568, .79)}
    for i, c in enumerate(CHAPTERS[:6]):
        x, y = x0 + (i % 3) * (cw + gx), y0 + (i // 3) * (ch + gy); box(im, (x, y, x + cw, y + ch), w=12); q = (x + 6, y + 6, cw - 12, 700)
        if c['n'] in art_:
            n, fx, fy, fw = art_[c['n']]; a = crop(n, fx, fy, fw, (q[2], q[3])); mk = PA + n + '_a.png'
            if c['n'] == 7:      # the cover figure on red
                full = Image.open(mk).convert('L'); s0 = src(n); g = Image.new('RGB', s0.size, R); e = ImageDraw.Draw(g); r_ = s0.width * .41; e.ellipse((s0.width / 2 - r_, s0.height * .40 - r_, s0.width / 2 + r_, s0.height * .40 + r_), fill=WH); g.paste(s0, (0, 0), full.resize(s0.size, Image.LANCZOS)); ww = fw * s0.width; hh = ww * q[3] / q[2]; a = g.crop((int(s0.width / 2 - ww / 2), int(s0.height * .43 - hh / 2), int(s0.width / 2 + ww / 2), int(s0.height * .43 + hh / 2))).resize((q[2], q[3]), Image.LANCZOS)
            im.paste(a, (q[0], q[1])); d.line((x, y + 706, x + cw, y + 706), fill=K, width=10)
        else: held(im, (q[0] + 14, q[1] + 14, q[0] + q[2] - 14, q[1] + q[3] - 14), 'NOT OPENED YET', f"chapter {c['n']} goes here")
        d.text((x + cw / 2, y + 760), f"CASE {c['n']}", font=CB(40), fill=K, anchor='mm'); t = name(c).upper(); d.text((x + cw / 2, y + 836), t, font=fit(t, BANG, cw - 76, 98), fill=R if c['title'] else GREY, anchor='mm')
        d.text((x + cw / 2, y + 922), f"PAGE {c['start']}", font=CB(50), fill=K, anchor='mm')
    r = (S0 + 20, 2610, S1 - 20, 2830); box(im, r, w=12); d.text((W / 2, 2664), 'OTHER EVIDENCE', font=BANG(66), fill=R, anchor='mm')
    t = f"{name(CH['bonus']).upper()}: PAGE {CH['bonus']['start']}.  RESIDENTS AND MORE: PAGE {PAGE['res1']}."; d.text((W / 2, 2730), t, font=CB(42), fill=K, anchor='mm'); d.text((W / 2, 2786), f"HOW LOUD IS THAT NOISE: PAGE {PAGE['sfx1']}.", font=CB(42), fill=K, anchor='mm'); save(im, 'contents')

# ---------------------------------------------------------------- 4. splash: everybody is being very quiet
@page
def splash():
    im = ging(); a = src('book2/wel3'); a = cover_fit(a, (W, 2170), .5, .75); im.paste(a, (0, 0)); d = ImageDraw.Draw(im); d.rectangle((0, 2160, W, 2182), fill=K)
    title(im, 'WELCOME BACK TO', W / 2, 2325, 170, rot=-2); title(im, 'CRANBERRY HILLS', W / 2, 2560, 270, rot=-2); box(im, (470, 2765, W - 470, 2885), w=10); d.text((W / 2, 2826), 'PLEASE KEEP IT DOWN.', font=CB(70), fill=K, anchor='mm'); save(im, 'splash')

# ---------------------------------------------------------------- open slots: one opener page for each chapter that is not here yet
def folder(im, r, tab):
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = r; k = 26      # a closed case folder, drawn
    d.polygon([(x0 + k, y0 + k), (x1 + k, y0 + k), (x1 + k, y1 + k), (x0 + k, y1 + k)], fill=K); sc = dots((x1 - x0, y1 - y0), step=20, r=4, col=(170, 170, 170))
    q = [(x0, y0), (x0, y0 - 150), (x0 + 60, y0 - 190), (x0 + 900, y0 - 190), (x0 + 980, y0), (x1, y0), (x1, y1), (x0, y1)]; d.polygon(q, fill=WH); im.paste(sc, (x0, y0), sc); d.line(q + q[:2], fill=K, width=14, joint='curve'); d.line((x0, y0, x0 + 980, y0), fill=K, width=6)
    d.text((x0 + 490, y0 - 92), tab, font=fit(tab, BANG, 800, 120), fill=R, anchor='mm')
def slot(c):
    im = blank(); d = ImageDraw.Draw(im); bonus = c['n'] == 'bonus'; folder(im, (190, 640, 1920, 2700), 'BONUS COMIC' if bonus else f"CHAPTER {c['n']}")
    title(im, name(c).upper() if c['title'] else 'CASE NOT OPENED', W / 2 - 14, 1200, 300 if bonus else 215, rot=-3); b = (330, 1640, 1780, 2290); box(im, b)
    d.text((W / 2 - 14, 1750), f"PAGES {c['start']} TO {c['end']}", font=BANG(120), fill=K, anchor='mm')
    t = f"These pages are held for {'Farty Boys' if bonus else 'this chapter'}. {c['state']}"
    y = para(im, t, 400, 1870, 1310, CB(62), align='center'); para(im, f"{c['assume']} pages assumed, the same as {c['like']} in Volume 1." if 'like' in c else f"{c['assume']} pages, the cover included.", 400, y + 24, 1310, CI(52), align='center')
    stamp(im, 'OPEN SLOT', 1590, 2580, 150, rot=9); save(im, f"open-{c['n']}")
@page
def open_():
    for c in CHAPTERS:
        if not c['dir']: slot(c)

# ---------------------------------------------------------------- case reports
CASES = {
 7: dict(art=('chapter-7/0a', .5, .40, .66), crime='Noise. Four hundred counts.', suspects='Bongos, chips, a librarian, a mime, a cricket and four people who looked loud.', result='Very quiet. Then very loud.', note='The mime had nothing to say for himself.', stamp='LOUDER'),
 8: dict(art=('chapter-8/20a', .46, .42, .42), crime='A tree with no bullets on it.', suspects='Four hundred trees. One of them cracked.', result='One tear. One bullet. One city, on fire.', note='You were gone for one night.', stamp='WATERED'),
 9: dict(art=('page:market-price/35', .53, .53, .62), crime='All of them. He was gone for one night.', suspects='The whole city. A man with noodles in his coat.', result='One bullet, one microphone. Then it rained spaghetti.', note="We don't talk about it.", stamp='FREE'),
 10: dict(art=('page:crime-of-fashion/23', .5, .50, .74), crime='Somebody was hurting feelings.', suspects='Two pairs of incredible shoes.', result='Two officers, turned into spaghetti. Four boots, not a mark on them.', note='How many coats?', stamp='EXPIRED'),
 11: dict(art=('page:joy-ride/26', .52, .52, .74), crime='Loitering. Robbery. Kidnapping. All of it at the fun park.', suspects='A wheel with no place to be. A man who said "hands up". A bear.', result='Two rides, one booth, and a very big prize. All pasta.', note='It was his night off.', stamp='WINNER'),
 12: dict(art=('page:bench-warrant/22', .5, .53, .74), crime='He was the crime. He took the case.', suspects='Six benches. One of them had been listening.', result='Not charged. There was nothing left to charge him with.', note='Next time, say which one.', stamp='NO BENCH')}
def cases(key, ns):
    im = ging(); d = ImageDraw.Draw(im); title(im, 'CASE REPORTS', W / 2, 345, 260, rot=-2); x0, x1 = S0 + 25, S1 - 25; h = 735
    for i, n in enumerate(ns):
        y = 545 + i * (h + 22); c = CH[n]; box(im, (x0, y, x1, y + h), w=12); k = CASES.get(n); aw = 480
        if not k or not c['dir']:
            held(im, (x0 + 30, y + 30, x1 - 30, y + h - 30), f"CASE {n}: NOT COMMITTED YET", f"held for chapter {n}, page {c['start']}"); continue
        a, fx, fy, fw = k['art']; q = crop(a, fx, fy, fw, (aw, h - 12))
        if n == 7: s0 = src(a); g = Image.new('RGB', s0.size, R); g.paste(s0, (0, 0), Image.open(PA + a + '_a.png').convert('L').resize(s0.size, Image.LANCZOS)); ww = fw * s0.width; hh = ww * (h - 12) / aw; q = g.crop((int(fx * s0.width - ww / 2), int(fy * s0.height - hh / 2), int(fx * s0.width + ww / 2), int(fy * s0.height + hh / 2))).resize((aw, h - 12), Image.LANCZOS)
        im.paste(q, (x0 + 6, y + 6)); d.line((x0 + aw + 10, y, x0 + aw + 10, y + h), fill=K, width=10); X = x0 + aw + 46; ww = x1 - X - 40
        t = f"CASE {n}: {c['title'].upper()}"; d.text((X, y + 28), t, font=fit(t, BANG, ww, 92), fill=R); yy = y + 142
        for lab, tx in (('CRIME', k['crime']), ('SUSPECTS', k['suspects']), ('RESULT', k['result']), ("CHIEF'S NOTE", k['note'])):
            lw = d.textlength(lab + ':', font=BANG(56)) + 16; d.text((X, yy - 4), lab + ':', font=BANG(56), fill=K); f_ = CB(54); words = tx.split(' '); line = ''; xx = X + lw; w_ = ww - lw
            for w in words:
                if d.textlength((line + ' ' + w).strip(), font=f_) > w_: d.text((xx, yy), line, font=f_, fill=K); yy += 66; line = w; xx = X; w_ = ww
                else: line = (line + ' ' + w).strip()
            d.text((xx, yy), line, font=f_, fill=K); yy += 84
        if yy > y + h - 90: print('   ! case text low', n, yy, y + h)
        stamp(im, k['stamp'], x1 - 235, y + h - 95, 92, rot=8)
    save(im, key)
@page
def case1(): cases('case1', [7, 8, 9])
@page
def case2(): cases('case2', [10, 11, 12])

# ---------------------------------------------------------------- tally: counted from the pages of the chapters that are in
@page
def tally():
    """Turned into spaghetti, with the page: bongo player 12, woman with chips 16, librarian 20, mime 24, quiet man 28, loud shirt 29, bread 30, elbows 31, cricket 36.
    Shots fired: one for each of the nine. 'Bang' said out loud: page 59. The tear: page 84. The bullet: page 85.
    Market Price: one bullet into the microphone, page 28 of the chapter. Crime of Fashion: the Captain 37 and the Officer 38, one bullet each, and their four boots stay as they are. Joy Ride, by the chapter's own page: wheel man 12, coaster man 27, barker 36 (and two shots for the shelves). The bear, 43, is Salandra's. Bench Warrant: benches 11, 16, 18 (three), the judge's own 22."""
    rows = [('BONGO PLAYERS', 1), ('PEOPLE EATING CHIPS', 1), ('LIBRARIANS', 1), ('MIMES', 1), ('PEOPLE WHO LOOKED LOUD', 4), ('CRICKETS', 1), ('CRIMINALS, ALL AT ONCE', 'ALL'), ('FASHION POLICE', 2), ('MEN IN STRAW HATS', 3), ('BENCHES', 6)]; tot = sum(v for _, v in rows if v != 'ALL')      # Market Price: one bullet, every criminal in the city, nobody counted
    im = ging(); d = ImageDraw.Draw(im); title(im, 'SPAGHETTI TALLY', W / 2, 345, 250, rot=-2); x0, x1 = S0 + 25, S1 - 25; box(im, (x0, 545, x1, 2180), w=12)
    d.text((x0 + 50, 578), 'TURNED INTO SPAGHETTI BY SHRIMP, THIS TIME', font=CI(46), fill=K); y = 660; h = 150
    for t, v in rows:
        d.line((x0 + 40, y, x1 - 40, y), fill=(190, 190, 190), width=3); d.text((x0 + 50, y + h / 2), t, font=CB(62), fill=K, anchor='lm'); d.text((x1 - 90, y + h / 2), str(v), font=BANG(104), fill=R, anchor='mm'); v = 7 if v == 'ALL' else v; rg = np.random.default_rng(v + len(t))
        for i in range(v):      # noodle strokes
            x = x0 + 1120 + i * 62; P = [(x + 9 * math.sin(k * .9 + i) + rg.uniform(-2, 2), y + 18 + k * (h - 36) / 14) for k in range(15)]; d.line(P, fill=K, width=22, joint='curve'); d.line(P, fill=R, width=11, joint='curve')
        y += h
    for c in CHAPTERS[2:6]:
        d.line((x0 + 40, y, x1 - 40, y), fill=(190, 190, 190), width=3)
        if not c['dir']: dash(d, (x0 + 50, y + 16, x1 - 40, y + h - 14), w=5, col=GREY); d.text(((x0 + x1) / 2, y + h / 2), f"CHAPTER {c['n']}: NOT COUNTED YET", font=CB(50), fill=(110, 110, 110), anchor='mm')
        elif c['n'] in (9, 10, 11, 12): continue      # counted above
        else: print('   ! count chapter', c['n'], 'and add its rows to tally()')
        y += h
    a = (x0, 2215, x0 + 640, 2840); box(im, a, w=12); d.text(((a[0] + a[2]) / 2, 2300), 'SO FAR', font=BANG(92), fill=K, anchor='mm'); d.text(((a[0] + a[2]) / 2, 2535), str(tot), font=BANG(330), fill=R, anchor='mm'); d.text(((a[0] + a[2]) / 2, 2765), 'AND ALL THE CRIMINALS', font=CB(46), fill=K, anchor='mm')
    b = (x0 + 675, 2215, x1, 2840); box(im, b, w=12); L = ['COMPLAINTS: 400', 'COMPLAINTS ABOUT THE MIME: 11', 'TREES QUESTIONED: 400', f'BULLETS SPENT: {tot + 3}', 'TIMES HE JUST SAID "BANG": 1', 'TEARS: 1', 'BOOTS SPARED: 4', 'BEARS, BY HIS WIFE: 1', 'BULLETS LEFT: 0']
    for i, t in enumerate(L): d.text(((b[0] + b[2]) / 2, 2264 + i * 66), t, font=CB(46), fill=R if i == len(L) - 1 else K, anchor='mm')
    save(im, 'tally')

# ---------------------------------------------------------------- residents
RES = [
 [('SHRIMP DETECTIVE', 'every chapter', 'Took four hundred noise complaints personally. Has cried once, for work.', 'OUT OF BULLETS', ('chapter-8/35a', .47, .49, .80)),
  ('THE BONGO PLAYER', 'Noise Complaint, Joy Ride, Farty Boys', 'Loudness: medium. Tuesdays only. Would have stopped if somebody had asked. Somebody asked.', 'SPAGHETTI', ('chapter-7/5b', .52, .22, .26)),
  ('THE WOMAN WITH THE CHIPS', 'Noise Complaint, Root Cause', 'Extra crunch. Did not hear the complaint over the chips.', 'SPAGHETTI, STILL CRUNCHY', ('chapter-7/10b', .57, .52, .30)),
  ('THE LIBRARIAN', 'Noise Complaint, Market Price, Joy Ride, Bench Warrant, Farty Boys', 'Asked for silence. It was the loudest thing in the building.', 'SPAGHETTI, OVERDUE', ('chapter-7/14a', .57, .52, .34)),
  ('THE MIME', 'Noise Complaint, Root Cause, Market Price, Bench Warrant, Farty Boys', 'Eleven complaints. Denied nothing.', 'SPAGHETTI, QUIETLY', ('chapter-7/18a', .45, .27, .34)),
  ('THE FOUR WHO LOOKED LOUD', 'Noise Complaint, one loaf in Market Price and Bench Warrant', "A shirt, a loaf, some elbows, and a man who hadn't said anything yet.", 'THEY COULD HAVE', 'four')],
 [('THE CRICKET', 'Noise Complaint', 'Chirped. It was very quiet at the time, so everybody noticed.', 'VERY SMALL SPAGHETTI', ('chapter-7/29c', .57, .50, .56)),
  ('THE OFFICERS', 'Noise Complaint, Root Cause, Market Price, Bench Warrant, Farty Boys', 'Hands over their ears since Tuesday. Nobody has been able to tell them anything.', 'WHAT?!', ('chapter-7/42c', .72, .48, .30)),
  ('THE NOISY MAN', 'Noise Complaint, Root Cause, Market Price, Farty Boys', 'Plays everything, in front of the bank, all night. Was told that everyone had complained. Nodded. Got louder.', 'LOUD', ('chapter-7/37c', .53, .54, .62)),
  ('THE BURGLAR', 'Root Cause, Market Price', 'Was told to freeze. Gave it a minute. Carries a sack that is not his. It says so.', 'GONE', ('chapter-8/10b', .58, .42, .74)),
  ('THE BULLET TREE', 'Root Cause', 'Used to be dripping with ammunition. Ten years without a letter. Technically a potted plant.', 'WATERED, ONCE', ('chapter-8/20a', .46, .42, .44)),
  ('SALANDRA', 'Joy Ride', 'Asked for one nice evening. No clues, no shooting, no crimes. Then she read a label.', 'ARMED', ('page:joy-ride/33', .36, .535, .33))],
 [('THE MAN IN THE SANDALS', 'Crime of Fashion', 'Also in the socks. Somebody shined a light on them and said no. Then he said it again.', 'TWICE', ('page:crime-of-fashion/04', .57, .36, .46)),
  ('THE WOMAN IN THE SWEATER', 'Crime of Fashion', 'They taped off the sweater. She was still in it. It is a nice sweater, probably.', 'CRIME SCENE', ('page:crime-of-fashion/09', .60, .27, .44)),
  ('THE MAN IN THE BARREL', 'Crime of Fashion', 'Found it on the curb. It was made for a very small amount of pickles.', 'AN IMPROVEMENT', ('page:crime-of-fashion/10', .52, .46, .66)),
  ('THE MAN IN THE TIE', 'Crime of Fashion', 'Hired as bait. Asked when he should put on the costume. Has never had a ticket.', 'LOVE THE TIE', 'tie'),
  ('CAPTAIN COUTURE', 'Crime of Fashion', 'Fashion Police. Eight thousand sequins, all on duty. Carries scissors the length of an arm.', 'SPAGHETTI, SHOES FINE', 'captain'),
  ('OFFICER CUFF', 'Crime of Fashion', 'Fashion Police. Can see the belt. Wishes he could not.', 'SPAGHETTI, SHOES ALSO FINE', 'cuff')]]
CUT = dict(tie=('lineup3', .738, .385, .19), captain=('window3', .323, .44, .30), cuff=('window3', .608, .40, .30))      # out of the pictures made for the line-up: centre and width, shares of the width
def residents(key, head, L):
    im = ging(); d = ImageDraw.Draw(im); title(im, head, W / 2, 340, 250 if len(head) < 14 else 225, rot=-2); x0, x1 = S0 + 40, S1 - 40; h = 362; aw = 352
    for i, e in enumerate(L):
        y = 532 + i * (h + 17)
        if not e: held(im, (x0, y, x1, y + h), 'THIS ROOM IS EMPTY', 'held for somebody from chapters 9 to 12'); continue
        box(im, (x0, y, x1, y + h), w=10); n, seen, tx, st, a = e
        if a == 'four':
            for j, q in enumerate([('chapter-7/24a', .53, .33, .16), ('chapter-7/25a', .48, .20, .40), ('chapter-7/26a', .52, .55, .46), ('chapter-7/23b', .52, .30, .20)]): im.paste(crop(*q, (aw // 2, (h - 12) // 2)), (x0 + 6 + (j % 2) * (aw // 2), y + 6 + (j // 2) * ((h - 12) // 2)))
            d.line((x0 + 6 + aw // 2, y, x0 + 6 + aw // 2, y + h), fill=K, width=7); d.line((x0, y + h // 2, x0 + aw + 6, y + h // 2), fill=K, width=7)
        elif a in CUT: im.paste(crop('book2/' + CUT[a][0], *CUT[a][1:], (aw, h - 12)), (x0 + 6, y + 6))
        else: im.paste(crop(*a, (aw, h - 12)), (x0 + 6, y + 6))
        d.line((x0 + aw + 9, y, x0 + aw + 9, y + h), fill=K, width=9); X = x0 + aw + 44; d.text((X, y + 24), n, font=BANG(72), fill=R); d.text((X, y + 112), 'SEEN IN: ' + seen, font=CI(36), fill=K); yy = para(im, tx, X, y + 164, x1 - X - 30, CB(44), lead=1.22); d.text((X, y + h - 62), 'STATUS: ' + st, font=CB(40), fill=R)
        if yy > y + h - 64: print('   ! resident text low', n)
    save(im, key)
@page
def res1(): residents('res1', 'NOISY RESIDENTS', RES[0])
@page
def res2(): residents('res2', 'OF CRANBERRY HILLS', RES[1])
@page
def res3(): residents('res3', 'FASHION VICTIMS', RES[2])

# ---------------------------------------------------------------- teaser: what is in his pocket
@page
def teaser():
    im = blank(K); d = ImageDraw.Draw(im); sc = dots((W, H), step=22, r=4, col=(60, 60, 60)); im.paste(sc, (0, 0), sc); d.text((W / 2, 300), 'NEXT TIME IN CRANBERRY HILLS', font=BANG(110), fill=R, anchor='mm')
    # Ken's idea for Volume 3 (December 29): he finally gets to the bottom of Cranberry Hills, why the residents are the way they are, and what that means. The words are a draft
    f_ = CI(66); x, w_, h = 289, 1560, 520
    for i, (a, t, right) in enumerate([(('page:market-price/10', .53, .247, .72), 'THE CHIEF IS AN EEL.', 0), (('page:bench-warrant/30', .50, .655, .80), 'THE WITNESS IS AN EYE.', 1), (('chapter-8/20a', .47, .39, .80), 'THE TREE GROWS BULLETS.', 0)]):
        y = 430 + i * (h + 34); im.paste(crop(*a, (w_, h)), (x, y)); d.rectangle((x - 8, y - 8, x + w_ + 8, y + h + 8), outline=WH, width=10)
        tw = d.textlength(t, font=f_); q = (x + w_ - tw - 110 if right else x + 34, y + h - 134); d.rectangle((*q, q[0] + tw + 76, q[1] + 100), fill=WH, outline=K, width=8); d.text((q[0] + 38 + tw / 2, q[1] + 51), t, font=f_, fill=K, anchor='mm')
    d.text((W / 2, 2190), 'Nobody in this town has ever asked why.', font=CB(74), fill=WH, anchor='mm'); d.text((W / 2, 2325), 'IN VOLUME 3, HE ASKS.', font=BANG(170), fill=R, anchor='mm')
    for i, t in enumerate(['Shrimp Detective gets to the bottom of Cranberry Hills.', 'He may not like what it means.', 'He is a shrimp.']): d.text((W / 2, 2458 + i * 82), t, font=CB(60), fill=WH, anchor='mm')
    d.text((W / 2, 2765), 'SHRIMP DETECTIVE WILL RETURN.', font=BANG(120), fill=R, anchor='mm'); save(im, 'teaser')

# ---------------------------------------------------------------- thank you
@page
def thanks():
    import qrcode
    im = ging(); d = ImageDraw.Draw(im); title(im, 'COMPLAINT RECEIVED.', W / 2, 350, 210, rot=-3); box(im, (220, 590, 1918, 1290)); para(im, 'Thank you for reading so quietly.', 300, 650, 1538, BANG(110), fill=R, lead=1.05, align='center')
    para(im, 'Some of the cases in this book started as short animated films. Scan the code and turn the sound up. We already know about the noise.', 330, 850, 1478, CB(74), lead=1.32, align='center')
    q = qrcode.QRCode(border=2, box_size=20, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data('https://youtube.com/playlist?list=PLNmQumVO6xuE'); q.make(fit=True); qi = q.make_image(fill_color='black', back_color='white').convert('RGB').resize((640, 640), Image.NEAREST)
    box(im, (709, 1360, 1429, 2080), w=12); im.paste(qi, (749, 1400)); d.text((W / 2, 2140), 'THE FILMS: YOUTUBE PLAYLIST', font=BANG(70), fill=K, anchor='mm', stroke_width=10, stroke_fill=WH)
    for i, (n, fx, fy, fw, t) in enumerate([('chapter-7/12b', .53, .60, .84, 'CHIPS'), ('chapter-7/20b', .69, .74, .52, 'MIME'), ('chapter-7/31b', .50, .50, .98, 'CRICKET')]):
        x = S0 + 40 + i * 610; pic(im, crop(n, fx, fy, fw, (540, 500)), (x, 2220)); box(im, (x, 2720, x + 540, 2830), w=10); d.text((x + 270, 2777), 'QUIET NOW: ' + t, font=fit('QUIET NOW: ' + t, BANG, 500, 62), fill=R, anchor='mm')
    save(im, 'thanks')

# ---------------------------------------------------------------- how loud is that noise
NOISE = [
 [('ポコポコ', 'POKO POKO', 'Bongos. Officially medium.', 3), ('ペラッ', 'PERA', 'One sheet of paper turning over. Only 399 to go.', 1), ('ガサ ガサ', 'GASA GASA', 'A hand in a bag of chips.', 3), ('ドロッ', 'DORO', 'Somebody going soft.', 2), ('ドバァ', 'DOBAA', 'The same, but all at once.', 4),
  ('シーッ', 'SHII', 'Shhh. The loudest noise in any library.', 5), ('ビクッ', 'BIKU', 'A flinch. He says it was the wind.', 1), ('ヒュー', 'HYUU', 'Something falling. Usually a meatball.', 2), ('カツーン', 'KATSUUN', 'One incredible shoe, arriving.', 3), ('ちょこん', 'CHOKON', 'Sitting there, being very small.', 0)],
 [('ガタガタガタ', 'GATA GATA GATA', 'Every window on the street.', 4), ('ドンドン', 'DON DON', 'A drum. He has several.', 5), ('ギャーン', 'GYAAN', 'What he does when you ask him to stop.', 5), ('コクッ', 'KOKU', 'A polite nod.', 0), ('ゴソゴソ', 'GOSO GOSO', "Looking in a pocket. There's always more in it.", 1),
  ('ヘニャ', 'HENYA', 'Something that should be stiff, and is not.', 0), ('ギクッ', 'GIKU', 'Being caught with a sack.', 2), ('ぷるん', 'PURUN', 'A man, coming out of both ends of a barrel.', 1), ('ザック ザック', 'ZAKU ZAKU', 'Digging. Past the rocks. Past lunch.', 3), ('ポロッ', 'PORO', 'One tear, leaving.', 0)]]
def noise_pages():
    """the first page each noise is on, read from the chapters' own lettering"""
    o = {}
    for c in CHAPTERS:
        if not c.get('src') or not c['dir']: continue
        for m in re.finditer(r"^'(\d+)[a-z]':(.*)$", open(f"{plan.M}/source/film{c['src']}/letters.py", encoding='utf8').read(), re.M):
            for j in re.findall(r"jp\(\([^)]*\),'([^']+)'", m[2]): o.setdefault(j, c['start'] + int(m[1]))
    return o
def noises(key, head, L):
    im = ging(); d = ImageDraw.Draw(im); title(im, head, W / 2, 340, 260, rot=-2); x0, x1 = S0 + 45, S1 - 45; h = 212; bw = 535; at = noise_pages()
    for i, (j, ro, tx, v) in enumerate(L):
        y = 532 + i * (h + 16); box(im, (x0, y, x1, y + h), w=8); d.rectangle((x0, y, x0 + bw, y + h), fill=K); d.text((x0 + bw / 2, y + h / 2), j, font=fit(j, DELA, bw - 60, 104), fill=WH, anchor='mm'); X = x0 + bw + 34
        d.text((X, y + 20), ro, font=BANG(68), fill=R); p = f'PAGE {at[j]}'; d.text((x1 - 30, y + 44), p, font=CI(38), fill=K, anchor='rm'); d.text((X, y + 118), tx, font=fit(tx, CB, x1 - X - 24, 44), fill=K)
        w = 40; xs = x1 - 210 - 5 * (w + 8)      # loudness, out of five
        for k in range(5): hh = 16 + k * 10; q = (xs + k * (w + 8), y + 78 - hh, xs + k * (w + 8) + w, y + 78); d.rectangle(q, fill=R if k < v else WH, outline=K, width=4)
    d.text((W / 2, 2848), {'sfx1': 'THE BARS SHOW HOW LOUD IT IS. NO BARS MEANS NOBODY COMPLAINED.', 'sfx2': 'MORE NOISES WILL BE ADDED WHEN MORE NOISES ARE MADE.'}[key], font=CB(44), fill=K, anchor='mm', stroke_width=12, stroke_fill=WH); save(im, key)
@page
def sfx1(): noises('sfx1', 'HOW LOUD', NOISE[0])
@page
def sfx2(): noises('sfx2', 'IS THAT NOISE?', NOISE[1])

if __name__ == '__main__':
    os.makedirs(OUT2, exist_ok=True); D = {k.strip('-'): f for k, f in DO.items()}
    for k in sys.argv[1:] or D: D[k]()
