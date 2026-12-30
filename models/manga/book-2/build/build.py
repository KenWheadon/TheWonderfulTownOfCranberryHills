"""build.py OUT.pdf DPI QUALITY : the inside of Shrimp Detective, Volume 2 (KDP, 7 x 10 in), from plan.py.

    python models/manga/book-2/build/build.py review.pdf 110 72      # the one light copy for reading
    python models/manga/book-2/build/build.py print.pdf 300 92       # for KDP, only once every slot is filled and Ken is happy

Every page is the 2138 x 3075 print file, bleed included. A chapter that is not here yet is one opener page, and the pages it stands for
are skipped in the numbering, so the numbers, the contents and the left and right sides are those of the full book. The PDF's own page
labels carry the printed numbers too. For print, open slots stop the build.
Volume 1's build is not touched: only its renum.py is used, to repaint the chapters' page numbers."""
import io, json, os, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab import rl_config; rl_config.useA85 = 0
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../../book/build']
import plan, renum
K = (9, 9, 9); PW, PH = 7.125 * inch, 10.25 * inch; NUMF = ImageFont.truetype(plan.M + '/source/fonts/ComicNeue-Bold.ttf', 34); SHARED = {'author': plan.M + '/book/pages/author.png'}      # his page with the photos is Volume 1's
def where(p):
    if p['kind'] == 'ch': return p['file']
    if p['kind'] == 'open': return f"{plan.BOOK}/pages/open-{p['key']}.png"
    return None if p['key'] == 'blank' else SHARED.get(p['key'], f"{plan.BOOK}/pages/{p['key']}.png")
def one(a):
    p, dpi, q = a; f = where(p); n = p['page']
    if f is None: im = Image.new('RGB', (2138, 3075), (255, 255, 255)); st = 'blank'
    else:
        im = Image.open(f).convert('RGB')
        if im.size != (2138, 3075): raise SystemExit(f'{f} is {im.size}, not 2138 x 3075')
        if p['kind'] == 'ch': im, st = renum.renum(im, n)
        elif p['key'] in plan.NONUM: st = 'no number'
        else: d = ImageDraw.Draw(im); d.rectangle((999, 2879, 1139, 2925), fill=(255, 255, 255), outline=K, width=4); d.text((1069, 2902), str(n), font=NUMF, fill=K, anchor='mm'); st = 'number'
    w, h = round(7.125 * dpi), round(10.25 * dpi)
    if (w, h) != im.size: im = im.resize((w, h), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True, dpi=(dpi, dpi)); return b.getvalue(), st
def nofont(f):
    """reportlab names Helvetica on every page although no page uses it. KDP wants every named font embedded, so the name comes out"""
    import re, pikepdf
    with pikepdf.open(f, allow_overwriting_input=True) as d:
        for p in d.pages: p.Contents = d.make_stream(re.sub(rb'BT /F1 .*?ET', b'', p.Contents.read_bytes(), flags=re.S)); d.make_indirect(p.Resources); p.Resources = pikepdf.Dictionary({k: v for k, v in p.Resources.items() if k != '/Font'})
        d.remove_unreferenced_resources(); d.save(f)
if __name__ == '__main__':
    OUT, DPI, Q = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); bad = plan.check() + [f'missing: {where(p)}' for p in plan.PLAN if where(p) and not os.path.exists(where(p))]
    slots = [p['key'] for p in plan.PLAN if p['kind'] == 'open']
    if DPI >= 300 and slots: bad.append(f'open slots: {slots}. The print file waits for them')
    if DPI >= 300 and any(plan.is_rough(x) for x in plan.CHAPTERS): bad.append('chapters still in rough pages: ' + ', '.join(x['title'] for x in plan.CHAPTERS if plan.is_rough(x)))
    if bad: sys.exit('Page plan is off:\n  ' + '\n  '.join(bad))
    c = canvas.Canvas(OUT, pagesize=(PW, PH)); c.setTitle('Shrimp Detective, Volume 2'); c.setAuthor('Ken Wheadon'); log = []; count = {}
    with ProcessPoolExecutor(4) as ex:
        for i, (p, (jpg, st)) in enumerate(zip(plan.PLAN, ex.map(one, [(p, DPI, Q) for p in plan.PLAN]))):
            c.addPageLabel(i, style='ARABIC', start=p['page']); c.drawImage(ImageReader(io.BytesIO(jpg)), 0, 0, PW, PH)
            key = {('ch', x['dir']): x for x in plan.CHAPTERS}.get((p['kind'], p['key'])); t = None
            if key and p['page'] == key['start']: t = 'Bonus: Farty Boys' if key['n'] == 'bonus' else f"Chapter {key['n']}: {key['title']}"
            elif p['kind'] == 'open': t = f"Chapter {p['key']} (open slot)"
            elif p['kind'] == 'bk' and p['key'] in ('title', 'contents', 'case1', 'ad-1', 'ad-2', 'tally', 'lineup1', 'case2', 'teaser', 'author', 'thanks', 'sfx1'): t = dict(title='Title', contents='Contents', case1='Case reports', tally='Spaghetti tally', lineup1='The line-up', case2='Case reports, 10 to 12', teaser='Next time', author='About the author', thanks='Thank you', sfx1='How loud is that noise?').get(p['key'], 'Classifieds')
            if t: c.bookmarkPage(f'p{i}'); c.addOutlineEntry(t, f'p{i}', 0)
            c.showPage(); count[st] = count.get(st, 0) + 1; log.append(dict(page=p['page'], stands_for=p['span'], kind=p['kind'], what=str(p['key']), file=os.path.relpath(where(p), plan.M) if where(p) else None, number=st))
    c.save(); nofont(OUT); json.dump(dict(total=plan.TOTAL, in_this_pdf=len(plan.PLAN), open_slots=slots, rough=[x['title'] for x in plan.CHAPTERS if plan.is_rough(x)], numbers=count, pages=log), open(HERE + '/log.json', 'w'), indent=1); print(len(plan.PLAN), 'pages in the PDF,', plan.TOTAL, 'in the planned book', count)
