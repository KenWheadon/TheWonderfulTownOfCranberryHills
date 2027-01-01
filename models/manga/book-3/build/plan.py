"""plan.py : the page plan of Shrimp Detective, Volume 3. The one place that says what is on which page. pages.py and build.py both read it.
It works like Volume 2's: a chapter is shown in its rough pages, out of its rough PDF, until its finished pages are in ../../pages/NAME/.

    python plan.py        prints the plan
"""
import os, sys
import rough
HERE = os.path.dirname(os.path.abspath(__file__)); BOOK = os.path.dirname(HERE); M = os.path.dirname(BOOK)
CHAPTERS = [dict(n=n, dir=d, title=t, src=str(n), rough=f'{d}-chapter-{n}-rough.pdf') for n, d, t in [
    (13, 'smoking-gun', 'Smoking Gun'), (14, 'shell-game', 'Shell Game'), (15, 'tunnel-vision', 'Tunnel Vision'),
    (16, 'cleaning-house', 'Cleaning House'), (17, 'shelf-life', 'Shelf Life'), (18, 'house-arrest', 'House Arrest')]] + [
    dict(n='bonus', dir='floppy-business', title='Floppy Business', src='fl', rough='floppy-business-bonus-rough.pdf')]
FRONT = ['title', 'copyright', 'contents', 'splash']
BACK = ['tally', 'res1', 'res2', 'lineup1', 'lineup2', 'case1', 'case2', 'author', 'thanks', 'sfx1', 'sfx2', 'teaser1', 'teaser2']      # then a blank page: the very last page of a book is blank
SPREADS = [('res1', 'res2'), ('lineup1', 'lineup2'), ('case1', 'case2'), ('sfx1', 'sfx2'), ('teaser1', 'teaser2')]
NONUM = {'title', 'copyright', 'splash', 'blank'}
def is_rough(c): return not os.path.isdir(f"{M}/pages/{c['dir']}")
def home(c): return rough.make(f"{M}/{c['rough']}", f"{BOOK}/rough/{c['dir']}") if is_rough(c) else f"{M}/pages/{c['dir']}"
def files(c): d = home(c); return [f'{d}/{f}' for f in sorted(os.listdir(d)) if f.endswith('.png')]
def make():
    P = []; n = 1
    def add(kind, key, f=None):
        nonlocal n
        P.append(dict(page=n, kind=kind, key=key, file=f)); n += 1
    for k in FRONT: add('bk', k)
    for c in CHAPTERS:
        if n % 2 == 0: add('bk', 'blank')      # a chapter's cover is always on the right
        c['start'] = n; L = files(c); c['pages'] = len(L)
        for f in L: add('ch', c['dir'], f)
        c['end'] = n - 1
    if n % 2 == 0: add('bk', 'blank')
    for k in BACK: add('bk', k)
    if n % 2: add('bk', 'blank')
    add('bk', 'blank')
    return P
PLAN = make(); TOTAL = len(PLAN); PAGE = {p['key']: p['page'] for p in PLAN if p['kind'] == 'bk'}; CH = {c['n']: c for c in CHAPTERS}
def check():
    bad = [f"chapter {c['n']} starts on {c['start']}, a left-hand page" for c in CHAPTERS if c['start'] % 2 == 0]
    bad += [f'{a} and {b} do not face each other' for a, b in SPREADS if PAGE[a] % 2 or PAGE[b] != PAGE[a] + 1]
    if TOTAL % 2: bad.append(f'{TOTAL} pages, an odd number')
    sys.path.insert(0, M + '/source/film'); import trim      # the numbers printed on the chapters' pages come from there
    bad += [f"chapter {c['n']} starts on {c['start']} but its pages are numbered from {trim.FIRST[c['src']]} (FIRST in trim.py)" for c in CHAPTERS if trim.FIRST[c['src']] != c['start']]
    return bad
if __name__ == '__main__':
    print(TOTAL, 'pages'); last = None
    for p in PLAN:
        if p['kind'] == 'ch':
            if p['key'] != last: c = next(c for c in CHAPTERS if c['dir'] == p['key']); print(f"{c['start']}-{c['end']} {'' if c['n'] == 'bonus' else 'chapter '}{c['n']}, {c['title']}, {c['pages']} pages")
            last = p['key']
        else: print(p['page'], p['key'])
    print('\n'.join(check()) or 'all in place')
