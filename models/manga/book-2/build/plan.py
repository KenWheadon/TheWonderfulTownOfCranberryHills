"""plan.py : the page plan of Shrimp Detective, Volume 2. The one place that says what is on which page.
pages.py and build.py both read it, so contents, tally, noise guide and page numbers follow by themselves.

When a real chapter arrives: put its pages in ../../pages/NAME/ (00.png is its cover), set 'dir' and 'title' below, and run
pages.py and build.py again. Its length is counted from the folder. Until then it is one opener page in the review PDF and
`assume` pages in the numbering: its planned length, or the length of the chapter in the same place in Volume 1.
A chapter with 'rough' is shown in its approved rough pages, out of that PDF, until its finished pages are in ../../pages/NAME/.

    python plan.py        prints the plan
"""
import os
import rough
HERE = os.path.dirname(os.path.abspath(__file__)); BOOK = os.path.dirname(HERE); M = os.path.dirname(BOOK)
CHAPTERS = [
    dict(n=7, dir='noise-complaint', title='Noise Complaint', src='7'),
    dict(n=8, dir='root-cause', title='Root Cause', src='8'),
    dict(n=9, dir='market-price', title='Market Price', src='9', rough='market-price-chapter-9-rough.pdf'),
    dict(n=10, dir='crime-of-fashion', title='Crime of Fashion', src='10', rough='crime-of-fashion-chapter-10-rough.pdf'),
    dict(n=11, dir='joy-ride', title='Joy Ride', src='11', rough='joy-ride-chapter-11-rough.pdf'),
    dict(n=12, dir='bench-warrant', title='Bench Warrant', src='12', rough='bench-warrant-chapter-12-rough.pdf'),
    dict(n='bonus', dir='farty-boys', title='Farty Boys'),
]
DROP_END = {'farty-boys'}      # chapters whose last page is only the "From the mind of" credit
FRONT = ['title', 'copyright', 'contents', 'splash']
AFTER = {9: 'case1', 10: 'ad-1', 11: 'ad-2', 12: 'tally'}      # the page between this chapter and the next
FILL = {10: 'loud'}      # what stands on the page that is needed before a chapter so that it starts on the right; without one it is blank
BACK = ['res1', 'res2', 'res3', 'case2', 'lineup1', 'lineup2', 'teaser', 'author', 'sfx1', 'sfx2', 'personals', 'thanks']      # the plan adds a blank page at the end when the number is odd: the very last page is blank (Ken, December 29)
SPREADS = [('res1', 'res2'), ('lineup1', 'lineup2'), ('sfx1', 'sfx2')]
NONUM = {'title', 'copyright', 'splash', 'blank'}

def is_rough(c): return bool(c.get('rough')) and not os.path.isdir(f"{M}/pages/{c['dir']}")
def home(c):
    """where a chapter's pages are: the finished ones, or its approved rough pages until then"""
    return rough.make(f"{M}/{c['rough']}", f"{BOOK}/rough/{c['dir']}") if is_rough(c) else f"{M}/pages/{c['dir']}"
def files(c):
    """the pages of a chapter: the book's own version from ../chapters/ where there is one"""
    d = home(c); o = []
    for f in sorted(x for x in os.listdir(d) if x.endswith('.png')):
        b = f"{BOOK}/chapters/{c['dir']}/{f}"; o.append(b if os.path.exists(b) else f'{d}/{f}')
    return o[:-1] if c['dir'] in DROP_END else o

def make():
    """a list of (printed page number, kind, key, file or None, pages it stands for)"""
    P = []; n = 1; notes = []
    def add(kind, key, f=None, span=1):
        nonlocal n
        P.append(dict(page=n, kind=kind, key=key, file=f, span=span)); n += span
    for k in FRONT: add('bk', k)
    for i, c in enumerate(CHAPTERS):
        if n % 2 == 0 and c['n'] in FILL: add('bk', FILL[c['n']])
        elif n % 2 == 0: add('bk', 'blank'); notes.append(f"a page is needed before chapter {c['n']}, so that it starts on the right: page {n - 1} is blank for now")
        c['start'] = n
        if c['dir']:
            L = files(c); c['pages'] = len(L)
            for f in L: add('ch', c['dir'], f)
        else: c['pages'] = c['assume']; add('open', c['n'], None, c['assume'])
        c['end'] = n - 1
        if c['n'] in AFTER:
            k = AFTER[c['n']]
            if n % 2 == 1 and k.startswith('ad'): notes.append(f"chapter {c['n']} ends on an even page, so {k} has no place: use it elsewhere")
            else: add('bk', k)
    if n % 2 == 1: add('bk', 'blank')
    for k in BACK: add('bk', k)
    if n % 2 == 0: add('bk', 'blank')      # KDP wants an even number of pages
    return P, notes
PLAN, NOTES = make()
TOTAL = PLAN[-1]['page'] + PLAN[-1]['span'] - 1
PAGE = {p['key']: p['page'] for p in PLAN if p['kind'] == 'bk'}
CH = {c['n']: c for c in CHAPTERS}
def check():
    bad = [f"chapter {c['n']} starts on {c['start']}, a left-hand page" for c in CHAPTERS if c['start'] % 2 == 0]
    bad += [f'{a} and {b} do not face each other' for a, b in SPREADS if PAGE[a] % 2 or PAGE[b] != PAGE[a] + 1]
    if TOTAL % 2: bad.append(f'{TOTAL} pages, an odd number')
    return bad
if __name__ == '__main__':
    print(TOTAL, 'pages'); last = None
    for p in PLAN:
        if p['kind'] == 'ch' and p['key'] == last: continue
        last = p['key'] if p['kind'] == 'ch' else None
        c = next((c for c in CHAPTERS if p['kind'] == 'ch' and c['dir'] == p['key'] or p['kind'] == 'open' and c['n'] == p['key']), None)
        print(f"{p['page']}-{c['end']}" if c else p['page'], p['kind'], p['key'], c['title'] if c else '')
    print('\n'.join(NOTES + check()) or 'all in place')
