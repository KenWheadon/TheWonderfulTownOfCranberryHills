"""ads.py PAGE [OUT.png] : one of the Cranberry Hills ad pages for the Shrimp Detective print book.

    python ads.py 138    # page 1, after Angel Hair: the classifieds
    python ads.py 176    # page 2, after Served Cold: the classifieds again, another layout
    python ads.py 257    # page 3, back extras: posters on a wall

PAGE is the book page the ad sits on. It decides the layout (LAYOUT below), the bleed side and the
printed page number, so a page can move, or a fourth can be added, by changing LAYOUT only.
Writes ../pages/ad-PAGE.png at print size (2138 x 3075, 300 dpi, bleed on all sides of the file,
lettering kept 150 px in from every edge). The pictures on 138 and 176 are in art/: each is one business from a
finished short, rendered again for its ad (README.md). Page 257 was dropped from the book. Colours: ink, paper and red; Melikoi's blue only on his own ad.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build'))
from design import *
from PIL import ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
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

# ------------------------------------------------------------------ the classifieds, pages 138 and 176
def shot(im, name, r, fy=.5, border=8):
    """a picture from ads/art (made by shoot.py and ink_ad.py from the finished shorts), cover-fit into box r"""
    a = Image.open(os.path.join(HERE, 'art', name + '.png')).convert('RGB'); bw, bh = r[2] - r[0], r[3] - r[1]
    s = max(bw / a.width, bh / a.height); a = a.resize((max(bw, round(a.width * s)), max(bh, round(a.height * s))), Image.LANCZOS)
    x, y = (a.width - bw) // 2, int((a.height - bh) * fy); im.paste(a.crop((x, y, x + bw, y + bh)), (r[0], r[1]))
    ImageDraw.Draw(im).rectangle(r, outline=K, width=border)

def masthead(im, edition):
    d = ImageDraw.Draw(im); X0, X1 = 170, W - 170
    ctext(im, 'THE CRANBERRY HILLS', W / 2, 205, BANG(70)); ctext(im, 'CLASSIFIEDS', W / 2, 322, BANG(180))
    d.rectangle((X0, 418, X1, 432), fill=K); d.rectangle((X0, 442, X1, 446), fill=K)
    ctext(im, edition, W / 2, 477, CB(34)); d.rectangle((X0, 507, X1, 511), fill=K)

def stack(im, items, x0, x1, y0, y1):
    """centred lines, spread evenly between y0 and y1. items: (text, font function, size, colour)"""
    d = ImageDraw.Draw(im); L = []
    for t, fn, size, col in items:
        fo = fit(t, fn, x1 - x0, size); b = d.textbbox((0, 0), t, font=fo); L.append((t, fo, col, b[1], b[3] - b[1]))
    gap = (y1 - y0 - sum(l[4] for l in L)) / (len(L) + 1); y = y0 + gap
    for t, fo, col, top, h in L: d.text(((x0 + x1) / 2, y - top), t, font=fo, fill=col, anchor='ma'); y += h + gap

def ad(im, r, name, h, items, fy=.5):
    """picture on top, words below"""
    box(im, r, w=12); q = (r[0] + 26, r[1] + 26, r[2] - 26, r[1] + 26 + h); shot(im, name, q, fy); stack(im, items, r[0] + 36, r[2] - 36, q[3] + 2, r[3] - 14)

def classifieds(n):
    im = blank(); X0, X1, G = 170, W - 170, 32
    masthead(im, 'LATE EDITION  ·  PRICE: ONE MEATBALL  ·  PLEASE DO NOT STAND STILL WHILE READING')
    # Tony's Pizza, full width
    r = (X0, 542, X1, 1276); box(im, r, w=12); shot(im, 'pizza', (r[0] + 26, r[1] + 26, r[0] + 1026, r[3] - 26))
    a, b = r[0] + 1060, r[2] - 40; title(im, "TONY'S PIZZA", (a + b) / 2, r[1] + 130, 126)
    stack(im, [('We have an open kitchen.', CB, 60, K), ('YOU CAN SEE', BANG, 128, R), ('EVERYTHING.', BANG, 128, R), ('Please face the window.', CB, 60, K), ('No substitutions.', CI, 48, K)], a, b, r[1] + 225, r[3] - 30)
    # the Rug Exchange and Dennis
    ad(im, (X0, 1308, 1310, 2048), 'rugs', 470, [('PERSIAN DOWN FORTY. BUY THE DIP.', BANG, 100, R), ('Shag, Berber, bath mats. All sales final.', CB, 48, K)])
    ad(im, (1310 + G, 1308, X1, 2048), 'dennis', 452, [('DENNIS', BANG, 104, K), ('ATTORNEY AT LAW', BANG, 62, R), ('Payment accepted in wool.', CB, 44, K)], fy=.9)
    # three small ones
    cw = (X1 - X0 - 2 * G) // 3; y0, y1 = 2080, 2842
    for i, (name, items) in enumerate([
        ('mart', [('MEGA MART RETURNS', BANG, 78, R), ('30 days. No exceptions.', CB, 46, K), ('Not even you.', CB, 46, K), ('Have a nice day.', CI, 44, K)]),
        ('laundry', [('SUDS & DUDS', BANG, 98, R), ('LAUNDROMAT', BANG, 58, K), ('Wash $1.50. Quarters only.', CB, 44, K), ('Change machine: behind you.', CI, 44, K)]),
        ('shoes', [('SOLE MATES SHOES', BANG, 84, R), ('Buy one pair, get one free.', CB, 46, K), ('Four feet? Perfect.', CB, 46, K), ('Today only.', CI, 44, K)])]):
        x = X0 + i * (cw + G); ad(im, (x, y0, x + cw, y1), name, 368, items)
    return im

def magazine(n):
    im = blank(); X0, X1, G = 170, W - 170, 32
    masthead(im, 'MORNING EDITION  ·  PRICE: STILL ONE MEATBALL  ·  NO LOITERING NEAR THIS NEWSPAPER')
    # the vending machine, a tall one down the left, with a close look at the goods
    m = X0 + 660; r = (X0, 542, m, 1882); box(im, r, w=12); shot(im, 'gary', (r[0] + 26, r[1] + 26, r[2] - 26, r[1] + 716), .12); shot(im, 'ducks', (r[0] + 26, r[1] + 742, r[2] - 26, r[1] + 1050))
    stack(im, [("GARY'S SNACKS", BANG, 108, R), ('Chips. Candy. Water.', CB, 50, K), ("It's ducks. It's always been ducks.", CI, 44, K)], r[0] + 36, r[2] - 36, r[1] + 1052, r[3] - 14)
    # Melikoi: his blue
    r = (m + G, 542, X1, 1212); box(im, r, w=12); shot(im, 'melikoi', (r[0] + 26, r[1] + 26, r[0] + 586, r[3] - 26)); a, b = r[0] + 612, r[2] - 34
    ctext(im, 'MELIKOI', (a + b) / 2, r[1] + 110, fit('MELIKOI', BANG, b - a - 20, 170), fill=BLUE, stroke=7, sfill=K)
    stack(im, [('ALSO A DETECTIVE', BANG, 66, K), ('Whatever it was:', CB, 50, K), ('I DID IT.', BANG, 140, BLUE), ('14 Brine Street,', CB, 46, K), ('2nd floor', CB, 46, K), ('Come hunt me.', CI, 46, K)], a, b, r[1] + 190, r[3] - 24)
    # the bank
    r = (m + G, 1244, X1, 1882); box(im, r, w=12); shot(im, 'bank', (r[2] - 586, r[1] + 26, r[2] - 26, r[3] - 26)); a, b = r[0] + 34, r[2] - 612
    stack(im, [('FIRST', BANG, 120, R), ('NATIONAL BANK', BANG, 92, R), ('Your money is safe.', CB, 50, K), ('You cannot have it.', CB, 50, K), ('One window open.', CI, 44, K), ('"NEXT."', BANG, 90, K)], a, b, r[1] + 20, r[3] - 20)
    # sushi bar and diner
    cw = (X1 - X0 - G) // 2; y0, y1 = 1914, 2842
    ad(im, (X0, y0, X0 + cw, y1), 'sushi', 580, [('OMAKASE SUSHI BAR', BANG, 104, R), ('You do not order. He decides.', CB, 56, K), ('Eight seats. One knife.', CI, 50, K)])
    ad(im, (X1 - cw, y0, X1, y1), 'diner', 580, [("DOREEN'S DINER", BANG, 104, R), ('Lunch ends at 2:00. Soup is ready at 2:00.', CB, 56, K), ("Don't be late.", CI, 50, K)])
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
