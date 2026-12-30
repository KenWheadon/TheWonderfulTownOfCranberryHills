"""build.py REPO OUT.pdf DPI QUALITY : the interior of Shrimp Detective, Volume 1 (KDP 7 x 10 in, 262 pages).

    python models/manga/book/build/build.py . shrimp-detective-volume-1.pdf 300 92    # full quality
    python models/manga/book/build/build.py . review.pdf 150 80                          # lighter, to read

Follows the page plan in ../TODO.md. Every page is the 2138 x 3075 print file (bleed included), so the
PDF is exactly what goes to Amazon: no labels, no cover pages, no draft marks. Book-only changes happen
here and never in the chapter folders:
  - each chapter's closing "From the mind of" page is left out (DROP)
  - chapter page numbers are repainted to their place in the book (renum.py; full-bleed art is left alone)
  - The Cut's last story page loses its end credit (it moved to the copyright page)
  - back-matter pages get their page-number box with the right number
  - the last page (262) is pure white
Writes log.json beside this script with the page map. A fourth argument (old style, a draft json) is
still accepted and ignored.
"""
import io, json, os, sys
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import renum
from reportlab import rl_config; rl_config.useA85 = 0      # store the JPEGs as they are, a fifth smaller file, same pictures
a = [x for x in sys.argv[1:] if not x.endswith('.json')]
REPO, OUT, DPI, Q = a[0], a[1], int(a[2]), int(a[3])
M = REPO + '/models/manga'; BK = M + '/book/pages/'
NUMF = ImageFont.truetype(M + '/source/fonts/ComicNeue-Bold.ttf', 34)
PW, PH = 7.125 * inch, 10.25 * inch
K = (9, 9, 9)

CH = [('al-dente', 'Chapter 1: Al Dente'), ('the-cut', 'Chapter 2: The Cut'), ('finger-food', 'Chapter 3: Finger Food'),
      ('angel-hair', 'Chapter 4: Angel Hair'), ('served-cold', 'Chapter 5: Served Cold'),
      ('second-opinion', 'Chapter 6: Second Opinion'), ('fresh-pasta', 'Bonus: Fresh Pasta')]
DROP = {'al-dente', 'finger-food', 'angel-hair', 'served-cold', 'second-opinion', 'fresh-pasta'}   # closing credit page left out

def chapter(d):
    files = sorted((f for f in os.listdir(f'{M}/pages/{d}') if f.endswith('.png')), key=lambda f: int(f[:-4]))
    return [('ch', d, f'{M}/pages/{d}/{f}') for f in (files[:-1] if d in DROP else files)]

def bk(key, numbered=True): return ('bk', key, BK + key + '.png', numbered)

# ---- the 264-page plan (TODO.md)
PLAN = [bk('title', False), bk('copyright', False), bk('contents'), bk('splash', False)]      # page 2 holds the copyright and the dedication
for d, t in CH:
    PLAN += chapter(d)
    if d == 'finger-food': PLAN.append(bk('case1'))
    if d == 'angel-hair': PLAN.append(bk('ad-138'))
    if d == 'served-cold': PLAN.append(bk('ad-176'))
    if d == 'second-opinion': PLAN.append(bk('tally'))
PLAN += [bk('res1'), bk('res2'), bk('lineup1'), bk('lineup2'), bk('case2'), bk('teaser'), bk('author'),
         bk('thanks'), bk('sfx1'), bk('sfx2'), ('blank', 'blank', None)]      # Dec 29, Ken: no author's note, so no ad page at the back

# ---- checks against the plan
where = {}
for i, p in enumerate(PLAN, 1):
    if p[0] == 'ch': where.setdefault(p[1], i)
    else: where[p[1]] = i
START = {'al-dente': 5, 'the-cut': 31, 'finger-food': 61, 'angel-hair': 97, 'served-cold': 139, 'second-opinion': 177, 'fresh-pasta': 223}
FIXED = {'case1': 96, 'ad-138': 138, 'ad-176': 176, 'tally': 222, 'res1': 252, 'lineup1': 254, 'case2': 256,
         'teaser': 257, 'author': 258, 'thanks': 259, 'sfx1': 260, 'copyright': 2, 'blank': 262}
bad = [f'{k} on {where.get(k)}, plan says {v}' for k, v in {**START, **FIXED}.items() if where.get(k) != v]
if len(PLAN) != 262: bad.append(f'{len(PLAN)} pages, plan says 262')
if bad: sys.exit('Page plan is off:\n  ' + '\n  '.join(bad))
missing = [p[2] for p in PLAN if p[2] and not os.path.exists(p[2])]
if missing: sys.exit('Missing pages:\n  ' + '\n  '.join(missing))

def numbox(im, n):
    d = ImageDraw.Draw(im); d.rectangle((999, 2879, 1139, 2925), fill=(255, 255, 255), outline=K, width=4)
    d.text((1069, 2902), str(n), font=NUMF, fill=K, anchor='mm')

c = canvas.Canvas(OUT, pagesize=(PW, PH)); c.setTitle('Shrimp Detective'); c.setAuthor('Ken Wheadon')
log = []; status = {}
for n, p in enumerate(PLAN, 1):
    kind, key = p[0], p[1]
    if kind == 'blank': im = Image.new('RGB', (2138, 3075), (255, 255, 255)); st = 'blank'
    else:
        im = Image.open(p[2]).convert('RGB')
        if im.size != (2138, 3075): sys.exit(f'{p[2]} is {im.size}, not 2138 x 3075')
        if kind == 'ch':
            if key == 'the-cut' and os.path.basename(p[2]) == '29.png':
                ImageDraw.Draw(im).rectangle((300, 2600, 1840, 2830), fill=K)      # end credit, moved to page 2
            im, st = renum.renum(im, n)
        else:
            st = 'number' if p[3] else 'no number'
            if p[3]: numbox(im, n)
    status[st] = status.get(st, 0) + 1
    log.append(dict(page=n, kind=kind, what=key, file=os.path.relpath(p[2], REPO) if p[2] else None, number=st))
    w, h = round(PW / inch * DPI), round(PH / inch * DPI)      # round, not int: at 300 dpi the page stays 2138 wide, not resampled to 2137
    if (w, h) != im.size: im = im.resize((w, h), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=Q, optimize=True, dpi=(DPI, DPI)); b.seek(0)
    c.drawImage(ImageReader(b), 0, 0, PW, PH); c.showPage()
c.save()
json.dump(dict(total=len(PLAN), numbers=status, pages=log), open(os.path.join(HERE, 'log.json'), 'w'), indent=1)
print('pages', len(PLAN), status)
