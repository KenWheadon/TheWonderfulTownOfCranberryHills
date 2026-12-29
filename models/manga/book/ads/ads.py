"""ads.py PAGE [OUT.png] : one of the Cranberry Hills ad pages for the Shrimp Detective print book.

    python ads.py 138    # page 1, after Angel Hair: the classifieds
    python ads.py 176    # page 2, after Served Cold: magazine back page with coupons
    python ads.py 257    # page 3, back extras: posters on a wall

PAGE is the book page the ad sits on. It decides the layout (LAYOUT below), the bleed side and the
printed page number, so a page can move, or a fourth can be added, by changing LAYOUT only.
Writes ../pages/ad-PAGE.png at print size (2138 x 3075, 300 dpi, bleed on all sides of the file,
lettering kept 150 px in from every edge). Art comes from print-art/ (chapters 1 to 6 and Fresh Pasta
only) and cover/art/. Colours: ink, paper and red; Melikoi's blue only on his own ad.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build'))
from design import *
from PIL import ImageChops

PA = M + '/print-art/'
BLUE = (24, 98, 222)
LUCK = lambda s: f('LuckiestGuy-Regular.ttf', s)
RAMP = lambda s: f('RampartOne-Regular.ttf', s)
CR = lambda s: f('ComicRelief-Bold.ttf', s)
SAFE = (150, 150, W - 150, 2840)          # above the page-number box

# ------------------------------------------------------------------ helpers
def load(name):
    """an inked panel from print-art (2x page size) or a cover cut-out"""
    p = PA + name + '.png' if '/' in name else ART + name + '.png'
    return Image.open(p).convert('RGB')

def pic(im, name, r, fx=.5, fy=.5, zoom=1.0, border=8):
    """fill box r with the panel, cover-fit, zoomed in round the point (fx, fy) of the panel"""
    a = load(name); bw, bh = r[2] - r[0], r[3] - r[1]
    s = max(bw / a.width, bh / a.height) * zoom
    a = a.resize((max(bw, int(a.width * s)), max(bh, int(a.height * s))), Image.LANCZOS)
    x = min(max(int(a.width * fx - bw / 2), 0), a.width - bw); y = min(max(int(a.height * fy - bh / 2), 0), a.height - bh)
    im.paste(a.crop((x, y, x + bw, y + bh)), (r[0], r[1]))
    if border: ImageDraw.Draw(im).rectangle(r, outline=K, width=border)

def fit(text, fnt, width, start, low=20):
    """largest font size <= start for which text fits width"""
    d = ImageDraw.Draw(Image.new('L', (1, 1))); s = start
    while s > low and d.textlength(text, font=fnt(s)) > width: s -= 2
    return fnt(s)

def ctext(im, text, cx, cy, fnt, fill=K, stroke=0, sfill=WH):
    ImageDraw.Draw(im).text((cx, cy), text, font=fnt, fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=sfill)

def lines(im, items, x, y, width, lead=1.25, align='left'):
    """items: (text, font, colour) paragraphs one after another; returns the y below them"""
    for t, fn, col in items:
        y = para(im, t, x, y, width, fn, fill=col, lead=lead, align=align) + int(fn.size * .35)
    return y

def dashed(im, r, dash=34, gap=20, w=7):
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = r
    for x in range(x0, x1, dash + gap): d.line((x, y0, min(x + dash, x1), y0), fill=K, width=w); d.line((x, y1, min(x + dash, x1), y1), fill=K, width=w)
    for y in range(y0, y1, dash + gap): d.line((x0, y, x0, min(y + dash, y1)), fill=K, width=w); d.line((x1, y, x1, min(y + dash, y1)), fill=K, width=w)

def scissors(im, x, y, s=1.0, rot=0):
    """a small pair of scissors for a cut line"""
    L = Image.new('RGBA', (int(120 * s), int(80 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); k = lambda *v: [q * s for q in v]
    d.ellipse(k(4, 6, 40, 36), outline=K, width=int(8 * s)); d.ellipse(k(4, 44, 40, 74), outline=K, width=int(8 * s))
    d.line(k(36, 28, 116, 52), fill=K, width=int(9 * s)); d.line(k(36, 52, 116, 26), fill=K, width=int(9 * s))
    L = L.rotate(rot, resample=Image.BICUBIC, expand=True); im.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)

def layer(size, fill=WH):
    return Image.new('RGBA', size, fill + (255,) if len(fill) == 3 else fill)

def place(im, L, cx, cy, rot=0, shadow=True):
    """paste a paper layer, turned, with a hard offset shadow like the book's other pages"""
    L = L.rotate(rot, resample=Image.BICUBIC, expand=True)
    if shadow:
        sh = Image.new('RGBA', L.size, K + (0,)); sh.putalpha(L.getchannel('A').point(lambda v: 255 if v > 128 else 0))
        im.paste(sh, (int(cx - L.width / 2 + 16), int(cy - L.height / 2 + 20)), sh)
    im.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L)

def tape(im, cx, cy, rot, w=230, h=70):
    t = Image.new('RGBA', (w, h), (255, 255, 255, 215)); d = ImageDraw.Draw(t)
    for x in range(0, w, 14): d.line((x, 0, x - 6, h), fill=(200, 200, 200, 120), width=2)
    d.rectangle((0, 0, w - 1, h - 1), outline=(9, 9, 9, 90), width=2)
    t = t.rotate(rot, resample=Image.BICUBIC, expand=True); im.paste(t, (int(cx - t.width / 2), int(cy - t.height / 2)), t)

# ------------------------------------------------------------------ page 1: the classifieds (after Angel Hair)
def classifieds(n):
    im = blank(); d = ImageDraw.Draw(im)
    X0, X1 = 170, W - 170
    # masthead
    ctext(im, 'THE CRANBERRY HILLS', W / 2, 225, BANG(70))
    ctext(im, 'CLASSIFIEDS', W / 2, 345, BANG(190))
    d.rectangle((X0, 445, X1, 459), fill=K); d.rectangle((X0, 471, X1, 475), fill=K)
    ctext(im, 'LATE EDITION  ·  PRICE: ONE MEATBALL  ·  PLEASE DO NOT STAND STILL WHILE READING', W / 2, 507, CB(34))
    d.rectangle((X0, 538, X1, 542), fill=K)

    # big ad: Tony's Pizza with the Eye Witness
    r = (X0, 580, X1, 1390); box(im, r, w=12)
    pic(im, 'chapter-4/34b', (r[0] + 30, r[1] + 30, r[0] + 820, r[3] - 30), fx=.5, fy=.42, zoom=1.0)
    tx = r[0] + 870; tw = r[2] - 40 - tx
    title(im, "TONY'S PIZZA", tx + tw / 2, r[1] + 140, 140, rot=-2)
    y = lines(im, [('We have an open kitchen.', CB(66), K), ('You can see everything.', CB(66), R)], tx, r[1] + 270, tw, align='center')
    d.line((tx + 60, y + 20, tx + tw - 60, y + 20), fill=K, width=5)
    y = lines(im, [('Slices. Pies. Witnesses.', CI(48), K), ('Open till late. Booths by the window.', CB(40), K)], tx, y + 55, tw, align='center')
    box(im, (tx + 20, r[3] - 190, tx + tw - 20, r[3] - 45), w=6)
    para(im, 'Small print: do not watch the kitchen. Face the window.', tx + 45, r[3] - 168, tw - 90, CB(36), align='center')

    # two middle ads
    a = (X0, 1430, 1049, 2170); b = (1089, 1430, X1, 2170)
    box(im, a, w=12)
    pic(im, 'chapter-4/25b', (a[0] + 25, a[1] + 25, a[2] - 25, a[1] + 380), fx=.42, fy=.4, zoom=1.15)
    ctext(im, 'DENNIS', (a[0] + a[2]) / 2, a[1] + 450, BANG(104))
    ctext(im, 'ATTORNEY AT LAW', (a[0] + a[2]) / 2, a[1] + 530, CB(44), fill=R)
    lines(im, [('"Objection! ...Lamp."', CI(46), K), ('Payment accepted in wool.', CB(40), K)], a[0] + 40, a[1] + 580, a[2] - a[0] - 80, align='center')

    box(im, b, fill=R, w=12)
    ctext(im, 'FIRST', (b[0] + b[2]) / 2, b[1] + 110, BANG(110), fill=WH, stroke=6, sfill=K)
    ctext(im, 'NATIONAL BANK', (b[0] + b[2]) / 2, b[1] + 220, BANG(96), fill=WH, stroke=6, sfill=K)
    ib = (b[0] + 45, b[1] + 300, b[2] - 45, b[3] - 45); box(im, ib, w=8)
    lines(im, [('We just do cheeseburgers now.', BANG(76), K), ('Line forms on the left.', CB(42), K), ('"Next." —Brenda', CI(48), R)], ib[0] + 30, ib[1] + 40, ib[2] - ib[0] - 60, align='center')

    # three small ads
    cw = (X1 - X0 - 2 * 30) // 3; ys = (2210, 2640)
    small = [("THE RUG EXCHANGE", [("Persian down forty.", CB(44), K), ("Buy the dip.", BANG(64), R)]),
             ("MEGA MART RETURNS", [("Haunted?", BANG(64), R), ("Return it.", CB(44), K), ("Have a nice day.", CI(40), K)]),
             ("LOST AND FOUND", [("Pearls.", BANG(64), R), ("Not those ones. The other pearls.", CB(40), K)])]
    for i, (h, body) in enumerate(small):
        x0 = X0 + i * (cw + 30); r = (x0, ys[0], x0 + cw, ys[1]); box(im, r, w=9)
        d.rectangle((r[0], r[1], r[2], r[1] + 84), fill=K)
        ctext(im, h, (r[0] + r[2]) / 2, r[1] + 44, fit(h, BANG, cw - 50, 58), fill=WH)
        lines(im, body, r[0] + 30, r[1] + 120, cw - 60, align='center')
    # pearls for the lost and found
    for k in range(8):
        cx = X0 + 2 * (cw + 30) + (cw - 7 * 64) // 2 + k * 64; cy = ys[1] - 52 + int(10 * math.sin(k))
        d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=WH, outline=K, width=5); d.ellipse((cx - 12, cy - 13, cx - 4, cy - 5), fill=K)

    # classified strip
    d.rectangle((X0, 2680, X1, 2684), fill=K)
    ads = ['FOR SALE: one stool. Innocent.', 'WANTED: a quiet night. Will pay.', 'FREE TO GOOD HOME: six bullets. Mostly used.']
    cw2 = (X1 - X0) // 3
    for i, t in enumerate(ads):
        para(im, t, X0 + i * cw2 + 20, 2705, cw2 - 40, CB(34), align='center')
        if i: d.line((X0 + i * cw2, 2700, X0 + i * cw2, 2820), fill=K, width=4)
    return im

# ------------------------------------------------------------------ page 2: magazine back page (after Served Cold)
def magazine(n):
    im = blank(K); d = ImageDraw.Draw(im)
    sc = dots((W, H), step=22, r=4, col=(60, 60, 60)); im.paste(sc, (0, 0), sc)
    X0, X1, G = 170, W - 170, 34

    # Melikoi, full width, his blue
    r = (X0, 170, X1, 1180); box(im, r, w=12)
    pic(im, 'chapter-5/15a', (r[0] + 25, r[1] + 25, r[0] + 860, r[3] - 25), fx=.48, fy=.43, zoom=1.25)
    tx = r[0] + 900; tw = r[2] - 30 - tx
    ctext(im, 'MELIKOI', tx + tw / 2, r[1] + 150, fit('MELIKOI', BANG, tw, 230), fill=BLUE, stroke=8, sfill=K)
    ctext(im, 'ALSO A DETECTIVE', tx + tw / 2, r[1] + 300, fit('ALSO A DETECTIVE', BANG, tw - 20, 100), fill=K)
    d.line((tx + 40, r[1] + 375, tx + tw - 40, r[1] + 375), fill=BLUE, width=8)
    y = lines(im, [('14 Brine Street, 2nd floor.', CB(52), K), ('Whatever it was:', CB(52), K), ('I did it.', BANG(120), BLUE)], tx, r[1] + 420, tw, align='center')
    para(im, 'Walk-ins welcome. Confessions while you wait.', tx + 10, r[3] - 120, tw - 20, CI(40), align='center')

    # two rows of two
    cw = (X1 - X0 - G) // 2; r1 = (1214, 1760); r2 = (1794, 2340)
    # Dot's Laundromat
    a = (X0, r1[0], X0 + cw, r1[1]); box(im, a, fill=R, w=12)
    ctext(im, "DOT'S", (a[0] + a[2]) / 2, a[1] + 105, BANG(130), fill=WH, stroke=7, sfill=K)
    ctext(im, 'LAUNDROMAT', (a[0] + a[2]) / 2, a[1] + 225, BANG(100), fill=WH, stroke=7, sfill=K)
    ib = (a[0] + 45, a[1] + 300, a[2] - 45, a[3] - 45); box(im, ib, w=8)
    lines(im, [('Open all night.', CB(46), K), ('The change machine is behind you.', BANG(58), R)], ib[0] + 25, ib[1] + 30, ib[2] - ib[0] - 50, align='center')
    # Gary's Vending
    b = (X0 + cw + G, r1[0], X1, r1[1]); box(im, b, w=12)
    ctext(im, "GARY'S VENDING", (b[0] + b[2]) / 2, b[1] + 95, fit("GARY'S VENDING", BANG, cw - 60, 110))
    for k in range(5):          # a row of vending buttons
        cx = b[0] + 120 + k * (cw - 240) / 4; d.rounded_rectangle((cx - 52, b[1] + 175, cx + 52, b[1] + 245), radius=14, fill=R if k == 2 else WH, outline=K, width=6)
        ctext(im, 'ABCDE'[k] + '1', cx, b[1] + 210, CB(38), fill=WH if k == 2 else K)
    lines(im, [("It's ducks.", BANG(92), K), ("It's always been ducks.", CB(48), R)], b[0] + 40, b[1] + 300, cw - 80, align='center')

    # Bureau of Forms
    a = (X0, r2[0], X0 + cw, r2[1]); box(im, a, w=12)
    d.rectangle((a[0], a[1], a[2], a[1] + 120), fill=K)
    ctext(im, 'BUREAU OF FORMS', (a[0] + a[2]) / 2, a[1] + 62, fit('BUREAU OF FORMS', BANG, cw - 60, 100), fill=WH)
    y = lines(im, [('Form 9 is due by five.', CB(50), K), ('Window two. Basement.', CB(50), K), ('Follow the beans.', BANG(80), R)], a[0] + 40, a[1] + 160, cw - 80, align='center')
    stamp(im, 'RECEIVED', a[2] - 150, a[3] - 70, 60, rot=-9)
    # Fire Department, with the hydrant
    b = (X0 + cw + G, r2[0], X1, r2[1]); box(im, b, w=12)
    pic(im, 'chapter-5/3c', (b[0] + 25, b[1] + 25, b[0] + 330, b[3] - 25), fx=.5, fy=.55, zoom=1.0)
    tx = b[0] + 360; tw = b[2] - 30 - tx
    ctext(im, 'CRANBERRY HILLS', tx + tw / 2, b[1] + 70, fit('CRANBERRY HILLS', BANG, tw, 70), fill=R)
    ctext(im, 'FIRE DEPT.', tx + tw / 2, b[1] + 160, fit('FIRE DEPT.', BANG, tw, 120))
    lines(im, [('We started it.', CB(44), K), ('We put it out.', CB(44), K), ("At least we're doing a job.", CI(42), R)], tx, b[1] + 250, tw, align='center')

    # coupon
    c = (X0, 2400, X1, 2830); box(im, c, w=0); d.rectangle(c, fill=WH)
    dashed(im, (c[0] + 18, c[1] + 18, c[2] - 18, c[3] - 18)); scissors(im, c[0] + 18, c[1] + 120, 1.1, rot=-90)
    d.rectangle((c[0] + 60, c[1] + 60, c[0] + 560, c[3] - 60), fill=R)
    ctext(im, 'NOW', c[0] + 310, c[1] + 160, BANG(120), fill=WH, stroke=6, sfill=K)
    ctext(im, 'SHOWING', c[0] + 310, c[1] + 275, BANG(110), fill=WH, stroke=6, sfill=K)
    tx = c[0] + 600; tw = c[2] - 60 - tx
    ctext(im, 'SPAGHETTI HANDS 2', tx + tw / 2, c[1] + 110, fit('SPAGHETTI HANDS 2', BANG, tw, 130))
    lines(im, [('Twelve dollars a llama.', CB(56), R), ('Clip this coupon. Save nothing. Act natural.', CB(40), K)], tx, c[1] + 190, tw, align='center')
    return im

# ------------------------------------------------------------------ page 3: posters on a wall (back extras)
def wall(n):
    im = blank(K); d = ImageDraw.Draw(im)
    # bricks: grey mortar lines in a dot screen over black
    sc = dots((W, H), step=20, r=4, col=(70, 70, 70)); im.paste(sc, (0, 0), sc)
    bh, bw = 120, 300
    for j, y in enumerate(range(0, H, bh)):
        d.line((0, y, W, y), fill=(120, 120, 120), width=6)
        for x in range(-(j % 2) * bw // 2, W, bw): d.line((x, y, x, y + bh), fill=(120, 120, 120), width=6)
    # stencil on the wall, half covered
    ctext(im, 'POST NO BILLS', W / 2, 250, BANG(170), fill=WH)

    # hot dog vendor, the big one
    P = layer((1100, 1500)); pic(P, 'chapter-6/ven2', (40, 40, 1060, 900), fx=.5, fy=.4, zoom=1.0)
    title(P, 'HOT DOGS', 550, 1000, 150, rot=-2)
    lines(P, [("It's not rocket science.", CB(56), K), ("It's just spaghetti.", BANG(84), R), ('Mustard. One twist of the tongs.', CI(42), K)], 60, 1110, 980, align='center')
    place(im, P, 700, 1150, rot=3); tape(im, 360, 430, -20); tape(im, 1080, 470, 25)

    # best doctor
    P = layer((780, 1060)); ImageDraw.Draw(P).rectangle((0, 0, 779, 140), fill=R)
    ctext(P, 'BEST DOCTOR', 390, 75, BANG(100), fill=WH, stroke=5, sfill=K)
    pic(P, 'chapter-6/8b', (35, 170, 745, 690), fx=.45, fy=.42, zoom=1.2)
    ctext(P, 'IN THE CITY', 390, 750, BANG(84))
    lines(P, [('Three to four days.', CB(52), K), ('In the fridge.', BANG(74), R)], 40, 820, 700, align='center')
    place(im, P, 1580, 1040, rot=-4); tape(im, 1580, 520, 4)

    # Doreen's diner, a paper menu
    P = layer((700, 640)); pd = ImageDraw.Draw(P)
    for y in range(0, 640, 46): pd.line((0, y, 700, y), fill=(255, 200, 196), width=3)
    ctext(P, "DOREEN'S", 350, 90, LUCK(96), fill=R)
    ctext(P, 'DINER', 350, 185, BANG(80))
    lines(P, [('Lunch ends at two.', CB(52), K), ('Soup is ready at two.', CB(52), K), ('Do the math.', CI(44), R)], 40, 270, 620, align='center')
    place(im, P, 1600, 1970, rot=5); tape(im, 1560, 1660, -8)

    # picture day, the photographer from Fresh Pasta
    P = layer((900, 900)); pic(P, 'fresh-pasta/10a', (35, 35, 865, 560), fx=.38, fy=.45, zoom=1.2)
    ctext(P, 'PICTURE DAY', 450, 640, BANG(118), fill=R, stroke=5, sfill=K)
    lines(P, [('Look at the camera.', CB(58), K), ('Not at the photographer.', CI(42), K)], 40, 710, 820, align='center')
    place(im, P, 640, 2330, rot=-3); tape(im, 300, 1910, 15); tape(im, 990, 1910, -12)

    # sushi man, a narrow flyer
    P = layer((560, 760)); pd = ImageDraw.Draw(P); pd.rectangle((0, 0, 559, 759), outline=K, width=10)
    ctext(P, 'OMAKASE', 280, 90, BANG(108), fill=R)
    ctext(P, 'おまかせ', 280, 200, DELA(70))
    lines(P, [('A regular day.', CB(48), K), ('Sushi man.', BANG(72), K)], 30, 280, 500, align='center')
    para(P, 'Not responsible for becoming an ox.', 40, 620, 480, CB(30), align='center')
    place(im, P, 1660, 2560, rot=-6); tape(im, 1660, 2190, 3)

    # a hotel matchbook stuck on with gum
    P = layer((420, 250), R); pd = ImageDraw.Draw(P); pd.rectangle((0, 190, 419, 249), fill=WH); pd.line((0, 190, 420, 190), fill=K, width=6)
    ctext(P, 'THE HOTEL', 210, 70, BANG(80), fill=WH, stroke=5, sfill=K)
    ctext(P, '$400. For the ambiance.', 210, 145, CB(32), fill=WH)
    ctext(P, 'STRIKE ON BACK', 210, 220, CB(26))
    place(im, P, 1130, 2760 - 120, rot=12)
    return im

LAYOUT = {138: classifieds, 176: magazine, 257: wall}

def make(n, out=None):
    im = LAYOUT[n](n)
    num(im, n)
    out = out or OUT + f'ad-{n}.png'
    im.save(out, dpi=(300, 300)); return out

if __name__ == '__main__':
    n = int(sys.argv[1]); print(make(n, sys.argv[2] if len(sys.argv) > 2 else None))
