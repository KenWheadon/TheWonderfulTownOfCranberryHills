"""ads.py PAGE [OUT.png] : one of the Cranberry Hills ad pages for the Shrimp Detective print book.

    python ads.py 138    # after Angel Hair: the classifieds
    python ads.py 176    # after Served Cold: the weekend classifieds

Redesigned Dec 29 after Ken's notes: each page is a newspaper classifieds page, every ad is for one
business and has a picture. PAGE is the book page the ad sits on; it picks the ads (PAGES below) and the
printed page number, so a page can move, or one can be added, by changing PAGES only.
Writes ../pages/ad-PAGE.png at print size (2138 x 3075, 300 dpi, bleed on all sides of the file, every
word at least 150 px from every edge). Pictures come from print-art/ and cover/art/, only from chapters
that come before the page (no spoilers). Colours: ink, paper and red; Melikoi's blue only on his own ad.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build'))
from design import *

PA = M + '/print-art/'
BLUE = (24, 98, 222)
X0, X1, G = 170, W - 170, 26           # text and frames stay well inside the safe area (150)

def load(name):
    if name.startswith('cover:'):
        a = Image.open(ART + name[6:] + '.png').convert('RGBA'); a = a.crop(a.getbbox())
        bg = Image.new('RGB', a.size, WH); bg.paste(a, (0, 0), a); return bg
    return Image.open(PA + name + '.png').convert('RGB')

def pic(im, name, r, fx=.5, fy=.5, zoom=1.0, border=6, contain=False):
    """fill box r with the picture (cover-fit, zoomed in round (fx, fy)), or fit it whole with contain"""
    a = load(name); bw, bh = r[2] - r[0], r[3] - r[1]
    if contain:
        s = min(bw / a.width, bh / a.height) * zoom; a = a.resize((int(a.width * s), int(a.height * s)), Image.LANCZOS)
        ImageDraw.Draw(im).rectangle(r, fill=WH); im.paste(a, (r[0] + (bw - a.width) // 2, r[1] + (bh - a.height) // 2))
    else:
        s = max(bw / a.width, bh / a.height) * zoom
        a = a.resize((max(bw, math.ceil(a.width * s)), max(bh, math.ceil(a.height * s))), Image.LANCZOS)
        x = min(max(int(a.width * fx - bw / 2), 0), a.width - bw); y = min(max(int(a.height * fy - bh / 2), 0), a.height - bh)
        im.paste(a.crop((x, y, x + bw, y + bh)), (r[0], r[1]))
    if border: ImageDraw.Draw(im).rectangle(r, outline=K, width=border)

def fit(text, fnt, width, start, low=24):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); s = start
    while s > low and max(d.textlength(t, font=fnt(s)) for t in text.split('\n')) > width: s -= 2
    return fnt(s)

def center_lines(im, items, x, y, width):
    """(text, font, colour) lines, each wrapped and centred; returns y below"""
    for t, fn, col in items:
        y = para(im, t, x, y, width, fn, fill=col, lead=1.2, align='center') + int(fn.size * .28)
    return y

def frame(im, r, w=7):
    """newspaper ad frame: a heavy rule with a hairline inside"""
    d = ImageDraw.Draw(im); d.rectangle(r, fill=WH, outline=K, width=w); d.rectangle((r[0] + w + 8, r[1] + w + 8, r[2] - w - 8, r[3] - w - 8), outline=K, width=2)

def ad(im, r, name, art, head, body, layout='top', split=.46, fx=.5, fy=.5, zoom=1.0, band=False, hcol=K, contain=False):
    """one ad: frame, picture, the business name, its pitch"""
    frame(im, r); d = ImageDraw.Draw(im); p = 30
    ix0, iy0, ix1, iy1 = r[0] + p, r[1] + p, r[2] - p, r[3] - p
    if band:          # the name on a black band across the top
        d.rectangle((r[0] + 15, r[1] + 15, r[2] - 15, r[1] + 120), fill=K)
        d.text(((r[0] + r[2]) / 2, r[1] + 68), name, font=fit(name, BANG, r[2] - r[0] - 80, 86), fill=WH, anchor='mm'); iy0 = r[1] + 140; name = None
    if layout == 'top':
        ph = (ix0, iy0, ix1, iy0 + int((iy1 - iy0) * split)); tx = (ix0, ph[3] + 24, ix1)
    else:
        ph = (ix0, iy0, ix0 + int((ix1 - ix0) * split), iy1); tx = (ph[2] + 28, iy0 + 10, ix1)
    pic(im, art, ph, fx, fy, zoom, contain=contain)
    x, y, x2 = tx; w = x2 - x
    big = layout == 'left'
    if name: y = center_lines(im, [(name, fit(name, BANG, w, 108 if big else 80), hcol)], x, y, w)
    center_lines(im, [(head, fit(head, BANG, w, 72 if big else 58), R)] + [(t, CB(40 if big else 36) if i == 0 else CI(36 if big else 32), K) for i, t in enumerate(body)], x, y, w)

def masthead(im, sub):
    d = ImageDraw.Draw(im)
    d.text((W / 2, 232), 'THE CRANBERRY HILLS', font=BANG(78), fill=K, anchor='mm')
    d.text((W / 2, 356), 'CLASSIFIEDS', font=BANG(186), fill=K, anchor='mm')
    d.rectangle((X0, 450, X1, 462), fill=K); d.rectangle((X0, 472, X1, 475), fill=K)
    d.text((W / 2, 506), sub, font=CB(34), fill=K, anchor='mm')
    d.rectangle((X0, 536, X1, 539), fill=K)

# ------------------------------------------------------------------ page after Angel Hair: art from chapters 1 to 4 only
def page138(n):
    im = blank(); masthead(im, 'LATE EDITION  ·  PRICE: ONE MEATBALL  ·  SHOPS, SERVICES AND OTHER EVIDENCE')
    c = (X1 - X0 - 2 * G) // 3; xa, xb, xc = X0, X0 + c + G, X0 + 2 * (c + G)
    y1, y2, y3, y4 = 570, 1250, 1900, 2840
    ad(im, (xa, y1, xb + c, y2), 'DENNIS', 'chapter-4/25b', 'ATTORNEY AT LAW',
       ['Hurt in an accident? Turned into spaghetti? Call Dennis.', 'Payment accepted in wool.'], layout='left', split=.52, fx=.40, fy=.45, zoom=1.2)
    ad(im, (xc, y1, X1, y2), 'CLEAR VISION OPTICAL', 'chapter-4/34b', 'EYE EXAMS',
       ['"I saw everything."', 'A satisfied customer'], band=True, split=.56, fx=.5, fy=.28, zoom=1.15)
    ad(im, (xa, y2 + G, xa + c, y3), 'STRING THEORY', 'chapter-4/22c', 'JEWELERS',
       ['Pearls restrung while you wait.'], fx=.55, fy=.80, zoom=1.3)
    ad(im, (xb, y2 + G, xb + c, y3), "MAMA ROSA'S", 'chapter-4/5d', 'MEATBALLS',
       ['Made fresh every day.', "Don't ask what's in them."], fx=.45, fy=.45, zoom=1.35)
    ad(im, (xc, y2 + G, X1, y3), 'THE OYSTER BAR', 'chapter-4/21b', 'LIVE MUSIC FRIDAYS',
       ['Shellfish welcome.'], fx=.35, fy=.22, zoom=1.0)
    ad(im, (xa, y3 + G, xa + c, y4), "BOB'S USED", 'cover:stool', 'FURNITURE',
       ['Stools, chairs and desks.', 'Some only slightly shot.'], split=.55, contain=True, zoom=.85)
    ad(im, (xb, y3 + G, X1, (y3 + y4) // 2), 'FIRST NATIONAL BANK', 'chapter-3/34a', 'OPEN 9 TO 5',
       ['Your money is safe with us.', 'We counted it twice.'], layout='left', split=.42, fx=.12, fy=.22, zoom=1.5)
    ad(im, (xb, (y3 + y4) // 2 + G, X1, y4), 'SPOTLESS CLEANERS', 'chapter-4/40a', 'SAUCE OUT OF ANYTHING',
       ['Even trench coats.', 'Same-day service.'], layout='left', split=.42, fx=.42, fy=.55, zoom=1.0)
    return im

# ------------------------------------------------------------------ page after Served Cold: art from chapters 1 to 5 only
def page176(n):
    im = blank(); masthead(im, 'WEEKEND EDITION  ·  STILL ONE MEATBALL  ·  SHOPS, SERVICES AND OTHER EVIDENCE')
    c = (X1 - X0 - 2 * G) // 3; xa, xb, xc = X0, X0 + c + G, X0 + 2 * (c + G)
    y1, y2, y3, y4 = 570, 1250, 1900, 2840
    ad(im, (xa, y1, xb + c, y2), 'MELIKOI', 'chapter-5/15a', 'ALSO A DETECTIVE',
       ['Private investigations. 14 Brine Street, 2nd floor.', 'Every case closed. Usually by confession.'], layout='left', split=.48, fx=.48, fy=.43, zoom=1.2, hcol=BLUE)
    ad(im, (xc, y1, X1, y2), 'HAT CITY', 'chapter-5/24c', 'FINE HATS FROM $9.99',
       ['Some customers pay forty.'], band=True, split=.56, fx=.30, fy=.55, zoom=1.0)
    ad(im, (xa, y2 + G, xa + c, y3), 'WATER DEPT.', 'chapter-5/3c', 'HYDRANT DOWN?',
       ['We put in a new one.', 'Again.'], fx=.5, fy=.50, zoom=1.0)
    ad(im, (xb, y2 + G, xb + c, y3), 'CITY SANITATION', 'chapter-5/10c', 'PICKUP EVERY MONDAY',
       ['Even if your trash can is spaghetti now.'], fx=.40, fy=.55, zoom=1.15)
    ad(im, (xc, y2 + G, X1, y3), 'DRY GOODS', 'chapter-5/2a', 'UMBRELLAS $5',
       ['The night is wet.', 'Like... water.'], fx=.5, fy=.40, zoom=1.0)
    ad(im, (xa, y3 + G, xb + c, y4 - 420), 'PICTURE PERFECT', 'chapter-5/18c', 'FRAMING',
       ['Frame the people you admire most.', 'Bulk discount on shrimp.'], layout='left', split=.50, fx=.22, fy=.30, zoom=1.6)
    ad(im, (xc, y3 + G, X1, y4 - 420), 'LUCKY FROG', 'chapter-2/0a', 'CARD ROOM',
       ['Poker nightly. Bring a stool.'], split=.42, fx=.5, fy=.42, zoom=1.0)
    # the cinema coupon, across the bottom
    r = (X0, y4 - 400, X1, y4); frame(im, r); d = ImageDraw.Draw(im)
    for x in range(r[0] + 20, r[2] - 20, 50): d.line((x, r[1] + 20, x + 28, r[1] + 20), fill=K, width=5); d.line((x, r[3] - 20, x + 28, r[3] - 20), fill=K, width=5)
    pic(im, 'chapter-3/16a', (r[0] + 50, r[1] + 50, r[0] + 560, r[3] - 50), fx=.72, fy=.30, zoom=1.0)
    tx, tw = r[0] + 600, r[2] - 50 - r[0] - 600
    center_lines(im, [('CRANBERRY HILLS CINEMA', fit('CRANBERRY HILLS CINEMA', BANG, tw, 64), K), ('SPAGHETTI HANDS 2', fit('SPAGHETTI HANDS 2', BANG, tw, 120), R),
                      ('Now showing. Bring this coupon for one free napkin.', CB(40), K)], tx, r[1] + 55, tw)
    return im

PAGES = {138: page138, 176: page176}

def make(n, out=None):
    im = PAGES[n](n); num(im, n)
    out = out or OUT + f'ad-{n}.png'; im.save(out, dpi=(300, 300)); return out

if __name__ == '__main__':
    print(make(int(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None))
