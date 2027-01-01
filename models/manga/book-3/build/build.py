"""build.py OUT.pdf DPI QUALITY : the inside of Shrimp Detective, Volume 3 (KDP, 7 x 10 in), from plan.py.

    python build/build.py review.pdf 90 30      # the one light copy for reading, under 20 MB for a phone

Every page is the 2138 x 3075 print file, bleed included. 300 dpi is refused while a chapter is still rough."""
import io, json, os, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab import rl_config; rl_config.useA85 = 0
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import plan
K = (9, 9, 9); PW, PH = 7.125 * inch, 10.25 * inch; NUMF = ImageFont.truetype(plan.M + '/source/fonts/ComicNeue-Bold.ttf', 34)
A = plan.BOOK + '/rough/author.png'; SHARED = {'author': A if os.path.exists(A) else plan.M + '/book/pages/author.png'}      # Volume 1's page. Until the one with his photos is on main, put a copy in rough/ (not in git)
MARKS = dict(title='Title', contents='Contents', tally='Spaghetti tally', res1='Residents', lineup1='The line-up', case1='Case reports', author='About the author', thanks='Thank you', sfx1='Strange noises')
def where(p): return p['file'] or (None if p['key'] == 'blank' else SHARED.get(p['key'], f"{plan.BOOK}/pages/{p['key']}.png"))
def one(a):
    p, dpi, q = a; f = where(p); im = Image.open(f).convert('RGB') if f else Image.new('RGB', (2138, 3075), (255, 255, 255))
    if im.size != (2138, 3075): raise SystemExit(f'{f} is {im.size}, not 2138 x 3075')
    if p['kind'] == 'bk' and p['key'] not in plan.NONUM: d = ImageDraw.Draw(im); d.rectangle((999, 2879, 1139, 2925), fill=(255, 255, 255), outline=K, width=4); d.text((1069, 2902), str(p['page']), font=NUMF, fill=K, anchor='mm')
    w, h = round(7.125 * dpi), round(10.25 * dpi); im = im if (w, h) == im.size else im.resize((w, h), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True, dpi=(dpi, dpi)); return b.getvalue()
if __name__ == '__main__':
    OUT, DPI, Q = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); bad = plan.check() + [f'missing: {where(p)}' for p in plan.PLAN if where(p) and not os.path.exists(where(p))]
    if DPI >= 300: bad += [f"chapter {c['n']} is still in rough pages" for c in plan.CHAPTERS if plan.is_rough(c)]
    if bad: sys.exit('Page plan is off:\n  ' + '\n  '.join(bad))
    c = canvas.Canvas(OUT, pagesize=(PW, PH)); c.setTitle('Shrimp Detective, Volume 3'); c.setAuthor('Ken Wheadon'); starts = {x['start']: f"{'Bonus' if x['n'] == 'bonus' else 'Chapter ' + str(x['n'])}: {x['title']}" for x in plan.CHAPTERS}
    with ProcessPoolExecutor(4) as ex:
        for i, (p, jpg) in enumerate(zip(plan.PLAN, ex.map(one, [(p, DPI, Q) for p in plan.PLAN], chunksize=4))):
            c.drawImage(ImageReader(io.BytesIO(jpg)), 0, 0, PW, PH); t = starts.get(p['page']) or (MARKS.get(p['key']) if p['kind'] == 'bk' else None)
            if t: c.bookmarkPage(f'p{i}'); c.addOutlineEntry(t, f'p{i}', 0)
            c.showPage()
    c.save(); print(plan.TOTAL, 'pages', round(os.path.getsize(OUT) / 1e6, 1), 'MB')
