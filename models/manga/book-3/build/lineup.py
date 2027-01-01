"""lineup.py : the line-up spread of Volume 3 (pages/lineup1.png, lineup2.png). Four suspects on the left page, five and the wind on the right, and nobody stands in the fold.
It takes the inked people of lineup_panels.py (../print-art/lineup/*.png) and draws the rest: a wall that measures guilt, the title, plates 1 to 10, the wind, and the glass with the witness behind it.

    python build/lineup.py pull ~/w      # after a render: cut the people out of ~/w/art13 .. art18 into print-art/lineup/
    python build/lineup.py               # the two pages; /tmp/lineup.png is a small one to look at"""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../../book/build']
from design import *
import plan
ART3 = plan.BOOK + '/print-art/lineup/'; SW = 2 * W; F = 2560; EYE, PXM, PH_ = 1.1, 505, 1500      # the floor on the page, and the camera of lineup_panels.py
WHERE = dict(fin=15, crab=13, eel=13, rock=14, dart=14, inspector=15, coat=16, kid=16, cart=17, window=18)
def pull(w):
    """every picture is twice page size. Save the figure alone, with the line round it, at page size"""
    import cv2; os.makedirs(ART3, exist_ok=True)
    for n, c in WHERE.items():
        a = Image.open(f'{w}/art{c}/lu_{n}.png').convert('RGB'); m = np.asarray(Image.open(f'{w}/art{c}/lu_{n}_a.png').convert('L').resize(a.size, Image.NEAREST))
        m = cv2.dilate((m > 100).astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); a.putalpha(Image.fromarray(m)); a = a.resize((a.width // 2, a.height // 2), Image.LANCZOS)
        g = a.getbbox(); q = a.crop(g); q.info.clear(); from PIL.PngImagePlugin import PngInfo; i = PngInfo(); i.add_text('box', ','.join(map(str, (*g, *a.size)))); q.save(ART3 + n + '.png', pnginfo=i, optimize=True); print(n, q.size)
def man(n, k=1.):
    """a figure, and where the middle of the floor under its feet is in it"""
    a = Image.open(ART3 + n + '.png'); x0, y0, _, _, aw, ah = map(int, a.text['box'].split(',')); a = a.convert('RGBA'); fx, fy = aw / 2 - x0, ah / 2 + EYE * PXM - y0
    return a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS), fx * k, fy * k

K_ = .93; FT = 152
L = ['INNOCENT', 'LOITERING', 'ONE EGG', 'SHIFTY', 'NO TICKET', 'BAD PARKING', 'HALF A FOOT', 'GUILTY']      # the wall measures guilt, by eye
#        who, and where its middle stands on the spread
WHO = [('fin', 620), ('crab', 1135), ('eel', 1457), ('rock', 1755), ('dart', 2340), ('inspector', 2612), ('coat', 2898), ('kid', 3140), ('cart', 3482)]
WIND = 3850
def draw():
    im = Image.new('RGB', (SW, H), WH); d = ImageDraw.Draw(im)
    for k, t in enumerate(L, 1):
        y = F - k * FT; c = R if k == 8 else K; d.line((0, y, SW, y), fill=K, width=6 if k % 2 == 0 else 3)
        d.text((165, y - 8), t, font=BANG(46), fill=c, anchor='ls'); d.text((SW - 165, y - 8), t, font=BANG(46), fill=c, anchor='rs')
        for x0 in (0, SW - 120, W - 60): d.line((x0, y + FT // 2, x0 + 120, y + FT // 2), fill=K, width=3)
    gust(im)
    d = ImageDraw.Draw(im); d.rectangle((0, F, SW, H), fill=K); fl = dots((SW, H - F), step=20, r=5, col=(70, 70, 70)); im.paste(fl, (0, F), fl); d.line((0, F, SW, F), fill=WH, width=6)
    for n, x in sorted(WHO, key=lambda q: ('eel', 'coat', 'cart').count(q[0]) == 0):      # the crab and the boy stand in front of their neighbors
        a, fx, fy = man(n, K_)
        if n == 'fin': a = a.crop((0, 0, a.width, min(a.height, int(fy + 14))))      # his shoes hang down below the kart: the floor hides them
        im.paste(a, (int(x - fx), int(F + 8 - fy)), a)
    for i, x in enumerate([x for _, x in WHO] + [WIND]):
        r = (x - 80, F + 50, x + 80, F + 190); d.rectangle(r, fill=WH, outline=K, width=8); d.text((x, F + 122), str(i + 1), font=BANG(104), fill=R if i == 9 else K, anchor='mm')
    title(im, 'THE LINE-UP', 760, 330, 230, rot=-3)
    d.text((SW - 165, 215), 'CRANBERRY HILLS POLICE DEPT.', font=BANG(80), fill=K, anchor='rm'); d.text((SW - 165, 302), 'Everybody here is guilty of something. Please guess what.', font=CI(46), fill=K, anchor='rm'); d.text((SW - 165, 362), 'Number 7 refuses to talk. Number 10 is the wind.', font=CI(46), fill=K, anchor='rm')
    glass(im)
    im.crop((0, 0, W, H)).save(plan.BOOK + '/pages/lineup1.png', dpi=(300, 300), optimize=True); im.crop((W, 0, SW, H)).save(plan.BOOK + '/pages/lineup2.png', dpi=(300, 300), optimize=True); im.resize((SW // 2, H // 2), Image.LANCZOS).save('/tmp/lineup.png'); print('lineup1 lineup2')

class Fine:
    """draws at twice the size and is laid on the page small, so that thin round lines have no steps"""
    def __init__(s, im): s.im = im; s.L = Image.new('RGBA', (2 * im.width, 2 * im.height), (255, 255, 255, 0)); s.d = ImageDraw.Draw(s.L)
    def two(s, q): return [(2 * x, 2 * y) for x, y in q]
    def line(s, q, fill, width, joint='curve'):
        Q = s.two(q); s.d.line(Q, fill=fill, width=2 * width, joint=joint); [s.d.ellipse((x - width, y - width, x + width, y + width), fill=fill) for x, y in (Q[0], Q[-1])]
    def polygon(s, q, fill): s.d.polygon(s.two(q), fill=fill)
    def ellipse(s, r, fill): s.d.ellipse([2 * v for v in r], fill=fill)
    def text(s, p, t, font, fill, anchor): s.d.text((2 * p[0], 2 * p[1]), t, font=CB(2 * font), fill=fill, anchor=anchor)
    def lay(s): L = s.L.resize(s.im.size, Image.BOX); s.im.paste(L.convert('RGB'), (0, 0), L.getchannel('A'))
def stroke(d, q, w=9):
    for c, x in ((WH, w + 16), (K, w)): d.line(q, fill=c, width=x, joint='curve')
def curl(x0, x1, y, a=30, ph=0., r=60, up=1, n=90, f=5):
    """one stroke of the wind, as in chapters 17 and 18: a long wave that ends in a curl at x1"""
    s = 1 if x1 > x0 else -1; q = [(x0 + (x1 - x0) * i / n, y + a * math.sin(ph + f * i / n) * (1 - (i / n) ** 4) ** 1.5) for i in range(n + 1)]; X, Y = q[-1]
    return q + [(X + s * r * (1 - v * .72) * math.sin(v * 8), Y - up * r + up * r * (1 - v * .72) * math.cos(v * 8)) for v in [j / 40 for j in range(41)]]
def leaf(d, x, y, r, a, col=K):
    P = [(-1, 0), (-.3, .45), (.5, .35), (1.2, -.05), (.5, -.35), (-.3, -.45)]; c, s = math.cos(a), math.sin(a); d.polygon([(x + r * (p * c - q * s), y + r * (p * s + q * c)) for p, q in P], fill=col)
def gust(im):
    d = Fine(im); w = WIND
    # he comes over the cart, and off again over the whole wall, in front of everybody
    for q in (curl(w - 100, w + 48, F - 215, 16, 0, 56), curl(w - 50, w + 46, F - 440, 12, 2, 50), curl(w - 200, w + 30, F - 700, 20, 1, 68), curl(w - 330, w - 30, F - 985, 20, 4, 60)): stroke(d, q, 10)
    for x, y, r, a in ((-70, 335, 20, .6), (70, 570, 18, 2.2), (-230, 800, 17, 4.), (-60, 830, 16, 5.1), (50, 95, 18, 1.1), (-170, 1085, 15, .3)): leaf(d, w + x, F - y, r, a)
    for q in (curl(2150, 1560, 1010, 52, .4, 92), curl(3760, 1000, 1222, 30, 0, 66, -1, f=17), curl(1900, 520, 860, 66, 3.4, 110)): stroke(d, q, 10)
    for x, y, r, a in ((1350, 1040, 22, .5), (1760, 790, 20, 2.), (820, 1010, 24, 3.6), (1180, 720, 18, 5.), (2030, 900, 20, 1.2)): leaf(d, x, y, r, a)
    d.lay()
def glass(im):
    d = ImageDraw.Draw(im); g = (2330, 440, 4110, 1130); d.rectangle(g, fill=K)
    a = Image.open(ART3 + 'window.png').convert('RGBA'); h = np.asarray(a.getchannel('A')); col = (h > 60).sum(0); mid = int(a.width * .28) + int(np.argmin(col[int(a.width * .28):int(a.width * .5)]))
    for part, hh, x, y in ((a.crop((0, 0, mid, a.height)), 900, 2590, 600), (a.crop((mid, 0, a.width, a.height)), 900, 3190, 480)):
        b = part.getbbox(); part = part.crop(b); k = hh / part.height; part = part.resize((round(part.width * k), hh), Image.LANCZOS); halo = part.getchannel('A').point(lambda v: 255 if v > 60 else 0)
        from PIL import ImageFilter; big = Image.new('L', (part.width + 40, hh + 40), 0); big.paste(halo, (20, 20)); big = big.filter(ImageFilter.MaxFilter(13)); L_ = Image.new('RGBA', big.size, (0, 0, 0, 0)); L_.paste(WH, (0, 0), big); L_.alpha_composite(part, (20, 20))
        X = x - 20 if x > 3000 else x - L_.width // 2; c = L_.crop((0, 0, min(L_.width, g[2] - 8 - X), min(L_.height, g[3] - 8 - y))); im.paste(c, (X, y), c)
    d.rectangle(g, outline=K, width=16); d.rectangle((g[0] - 26, g[1] - 26, g[2] + 26, g[3] + 26), outline=K, width=10); d.rectangle((g[0] - 60, g[3] + 20, g[2] + 60, g[3] + 34), fill=K)
    d = Fine(im); says(d, (2362, 458, 2850, 582), 'WHICH ONE DID IT?', (2850, 735), 2800); says(d, (2905, 500, 3185, 612), 'NEIGH.', (3205, 800), 3110); says(d, (2880, 975, 3320, 1105), 'SO, ALL OF THEM.', (2835, 815), 2960); d.lay()
def says(d, r, t, tip, bx, s=46):
    """a balloon; its tail goes from bx, on its middle line, to tip"""
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2; v = np.array([cy - tip[1], tip[0] - bx], float); v *= 26 / np.linalg.norm(v); d.polygon([(bx - v[0], cy - v[1]), tip, (bx + v[0], cy + v[1])], fill=WH); d.ellipse(r, fill=WH); d.text((cx, cy), t, font=s, fill=K, anchor='mm')
if __name__ == '__main__':
    if sys.argv[1:2] == ['pull']: pull(os.path.expanduser(sys.argv[2] if len(sys.argv) > 2 else '~/w'))
    draw()
