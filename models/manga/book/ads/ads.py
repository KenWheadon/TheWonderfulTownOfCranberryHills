"""ads.py PAGE [OUT.png] : one of the Cranberry Hills ad pages for the Shrimp Detective print book.

    python ads.py 138    # page 1, after Angel Hair: the classifieds
    python ads.py 176    # page 2, after Served Cold: the classifieds again, another layout

PAGE is the book page the ad sits on. It decides the layout (LAYOUT below), the bleed side and the
printed page number, so a page can move, or one can be added, by changing LAYOUT only.
Writes ../pages/ad-PAGE.png at print size (2138 x 3075, 300 dpi, bleed on all sides of the file,
lettering kept 150 px in from every edge). The pictures on 138 and 176 are in art/: each is one business from a
finished short, rendered again for its ad (README.md). Colours: ink, paper and red; Melikoi's blue only on his own ad.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build'))
from design import *

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE = (24, 98, 222)

# ------------------------------------------------------------------ helpers
def fit(text, fnt, width, start, low=20):
    """largest font size <= start for which text fits width"""
    d = ImageDraw.Draw(Image.new('L', (1, 1))); s = start
    while s > low and d.textlength(text, font=fnt(s)) > width: s -= 2
    return fnt(s)

def ctext(im, text, cx, cy, fnt, fill=K, stroke=0, sfill=WH):
    ImageDraw.Draw(im).text((cx, cy), text, font=fnt, fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=sfill)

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
    stack(im, [('FREE SPIT', BANG, 176, R), ('WITH EVERY ORDER.', BANG, 92, R), ('Extra spit? Just ask.', CB, 60, K), ('Floor pizza half price.', CB, 60, K), ('No substitutions.', CI, 48, K)], a, b, r[1] + 225, r[3] - 30)
    # the Rug Exchange and Dennis
    ad(im, (X0, 1308, 1310, 2048), 'rugs', 470, [('EVERY RUG PULLED BY HAND.', BANG, 112, R), ('Stand in the middle. We do the rest.', CB, 50, K)])
    ad(im, (1310 + G, 1308, X1, 2048), 'dennis', 452, [('DENNIS', BANG, 104, K), ('ATTORNEY AT LAW', BANG, 62, R), ('No evidence? He ate it.', CB, 46, K)], fy=.9)
    # three small ones
    cw = (X1 - X0 - 2 * G) // 3; y0, y1 = 2080, 2842
    for i, (name, items) in enumerate([
        ('mart', [('MEGA MART RETURNS', BANG, 78, R), ('Broken? Cursed? Haunted?', CB, 46, K), ('We take it back.', CB, 46, K), ('Souls: store credit only.', CI, 44, K)]),
        ('laundry', [('SUDS & DUDS', BANG, 98, R), ('LAUNDROMAT', BANG, 58, K), ('We get pastrami out.', CB, 46, K), ('Wash $1.50. Nutmeg extra.', CI, 44, K)]),
        ('shoes', [('SOLE MATES SHOES', BANG, 84, R), ('Now fitting trotters.', CB, 46, K), ('Buy a pair, get a pair free.', CB, 46, K), ('Extra legs welcome.', CI, 44, K)])]):
        x = X0 + i * (cw + G); ad(im, (x, y0, x + cw, y1), name, 368, items)
    return im

def weekend(n):
    im = blank(); X0, X1, G = 170, W - 170, 32
    masthead(im, 'MORNING EDITION  ·  PRICE: STILL ONE MEATBALL  ·  NO LOITERING NEAR THIS NEWSPAPER')
    # the vending machine, a tall one down the left, with a close look at the goods
    m = X0 + 660; r = (X0, 542, m, 1882); box(im, r, w=12); shot(im, 'gary', (r[0] + 26, r[1] + 26, r[2] - 26, r[1] + 716), .12); shot(im, 'ducks', (r[0] + 26, r[1] + 742, r[2] - 26, r[1] + 1050))
    stack(im, [("GARY'S SNACKS", BANG, 108, R), ('Hot ducks. Cold ducks. Diet ducks.', CB, 48, K), ('Exact change only. Ducks bite.', CI, 44, K)], r[0] + 36, r[2] - 36, r[1] + 1052, r[3] - 14)
    # Melikoi: his blue
    r = (m + G, 542, X1, 1212); box(im, r, w=12); shot(im, 'melikoi', (r[0] + 26, r[1] + 26, r[0] + 586, r[3] - 26)); a, b = r[0] + 612, r[2] - 34
    ctext(im, 'MELIKOI', (a + b) / 2, r[1] + 110, fit('MELIKOI', BANG, b - a - 20, 170), fill=BLUE, stroke=7, sfill=K)
    stack(im, [('ALSO A DETECTIVE', BANG, 66, K), ('Every case solved', CB, 50, K), ('SAME DAY.', BANG, 130, BLUE), ('It is usually me.', CB, 48, K), ('14 Brine Street, 2nd floor', CB, 46, K), ('Spaghetti removal extra.', CI, 44, K)], a, b, r[1] + 190, r[3] - 24)
    # the bank
    r = (m + G, 1244, X1, 1882); box(im, r, w=12); shot(im, 'bank', (r[2] - 586, r[1] + 26, r[2] - 26, r[3] - 26)); a, b = r[0] + 34, r[2] - 612
    stack(im, [('FIRST', BANG, 120, R), ('NATIONAL BANK', BANG, 92, R), ('CURRENCY NOW', BANG, 84, K), ('IN BURGERS.', BANG, 104, K), ('Savings kept warm.', CB, 50, K), ('Pickles not insured.', CI, 46, K)], a, b, r[1] + 20, r[3] - 20)
    # sushi bar and diner
    cw = (X1 - X0 - G) // 2; y0, y1 = 1914, 2842
    ad(im, (X0, y0, X0 + cw, y1), 'sushi', 580, [('OMAKASE SUSHI BAR', BANG, 104, R), ('Come in hungry. Leave as a llama.', CB, 56, K), ('Chef picks the animal.', CI, 50, K)])
    ad(im, (X1 - cw, y0, X1, y1), 'diner', 580, [("DOREEN'S DINER", BANG, 104, R), ('Fresh honey, straight from the waitress.', CB, 56, K), ('Slow food. Slower service.', CI, 50, K)])
    return im

LAYOUT = {138: classifieds, 176: weekend}

def make(n, out=None):
    im = LAYOUT[n](n)
    num(im, n)
    out = out or OUT + f'ad-{n}.png'
    im.save(out, dpi=(300, 300)); return out

if __name__ == '__main__':
    n = int(sys.argv[1]); print(make(n, sys.argv[2] if len(sys.argv) > 2 else None))
