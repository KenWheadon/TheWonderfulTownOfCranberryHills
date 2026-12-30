"""letter.py CHAPTER [NAMES..] : letters the pages of a chapter again for the book, from print-art/, where the book needs them different.

    HOME=/some/empty/folder python models/manga/book-2/build/letter.py 7
    HOME=/some/empty/folder python models/manga/book-2/build/letter.py 8
    HOME=/some/empty/folder python models/manga/book-2/build/letter.py 9      (10, fb)

Nothing is rendered and nothing in ../../pages/ changes: the results go to ../chapters/NAME/ and build.py takes them from
there before it looks in ../../pages/. A page is lettered again when
  - a balloon crossed the safe line (page.py now keeps the whole balloon inside, Ken's rule from Volume 1). AGAIN lists them.
  - it carried the closing credit, which moved to the copyright page (7: page 43, 8: page 41, 9: page 35, 10: page 40).
  - it is a flashback: "Literally one chapter ago." gets the dark caption, like "Literally two days ago." in Volume 1.
"""
import os, sys, shutil, glob
HERE = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(os.path.dirname(HERE))
CH = {'7': 'noise-complaint', '8': 'root-cause', '9': 'market-price', '10': 'crime-of-fashion', 'fb': 'farty-boys'}
AGAIN = {'9': '35', '10': '40', 'fb': '01 02 03 30', '7': '08 24 34 35 36 38 42 43', '8': '02 03 04 07 12 18 20 24 26 31 33 34 35 39 41'}
n = sys.argv[1]; names = sys.argv[2:] or AGAIN[n].split()
w = os.path.expanduser('~/w'); os.makedirs(w, exist_ok=True)
for a, b in (('source/film', 'film'), (f'source/film{n}', f'film{n}'), ('source/fonts', 'fonts'), (f'print-art/{CH[n]}' if n == 'fb' else f'print-art/chapter-{n}', f'art{n}')):
    if not os.path.exists(f'{w}/{b}'): shutil.copytree(f'{M}/{a}', f'{w}/{b}')
for f in glob.glob(f'{w}/film/*.py'):
    t = f'{w}/film{n}/{os.path.basename(f)}'
    if not os.path.lexists(t): os.symlink(f, t)
# page.py finds its book number from the folder it stands in, so it runs as a file of film7 or film8
shutil.copy(f'{w}/film/page.py', f'{w}/film{n}/page_book.py'); sys.path.insert(0, f'{w}/film{n}')
import letters as LT
from trim import at
K, Wh = LT.K, LT.Wh
if n == '7':
    def end(C):
        C.sfx(at(1000, 2230), 'DUUUUN!', 520, rot=-5, fill=LT.R, edge=K, halo=Wh, seed=3); (x0, y0), (x1, y1) = at(560, 2560), at(1440, 2740)
        C.d.rectangle([v * C.k for v in (x0, y0, x1, y1)], fill=Wh, outline=K, width=6 * C.k); C.text(at(1000, 2652), 'TO BE CONTINUED', 'talk', 84, K)
        C.bubble(at(470, 330), 'WHAT...', size=100, tip=at(900, 900), tail=.35); C.bubble(at(1500, 560), 'NOW?', size=130, tip=at(1100, 950), tail=.35)
    LT.FX['43'] = [end]
if n == '8':
    LT.FX.pop('41')
    LT.L['34c'] = [('caption', (.05, .08), 'LITERALLY ONE CHAPTER AGO.', dict(size=52, dark=True)), *LT.L['34c'][1:]]
if n == '9': LT.FX.pop('35')
if n == '10':
    def end(C): C.caption(at(110, 110), 'THE COAT STAYS.', size=92); C.caption(at(900, 2330), 'THE SHOES WERE EVIDENCE.', size=80)      # without the end note
    LT.FX['40'] = [end]
import page_book as PG
out = f'{os.path.dirname(HERE)}/chapters/{CH[n]}'; os.makedirs(out, exist_ok=True)
for g in PG.PAGES:
    if g['name'] in names:
        PG.make(g); from PIL import Image
        im = Image.open(f"{PG.O}{g['name']}.png").convert('RGB')
        if n == '9' and g['name'] == '35': im.paste((255, 255, 255), (1105, 2865, 1215, 2935))      # a stray curve on his coat, under the note before
        im.save(f"{out}/{g['name']}.png", optimize=True, dpi=(300, 300))
