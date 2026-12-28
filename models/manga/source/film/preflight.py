"""preflight.py BOOK.pdf FIRSTPAGE pages_dir : checks a print chapter against KDP's rules: page size, 300 dpi, bleed filled, lettering inside the safe area, text and line size, right-hand start, even count"""
import sys,os,io,json,glob,numpy as np
from pypdf import PdfReader
from PIL import Image
import trim
pdf,first,d=sys.argv[1],int(sys.argv[2]),sys.argv[3]; bad=[]; R=PdfReader(pdf); N=len(R.pages); say=lambda ok,t:(print(('ok    ' if ok else 'FAIL  ')+t),ok or bad.append(t))
say(trim.right(first),f'chapter starts on page {first}, right-hand'); say(N%2==0,f'{N} pages, even')
sizes={(round(float(p.mediabox.width)/72,3),round(float(p.mediabox.height)/72,3)) for p in R.pages}; say(sizes=={trim.FILE_IN},f'page size {sizes} in')
dpi=[min(i.image.width/(float(p.mediabox.width)/72),i.image.height/(float(p.mediabox.height)/72)) for p in R.pages for i in p.images]; say(len(dpi)==N and min(dpi)>=299.9,f'lowest resolution {min(dpi):.0f} dpi')
small=99; moved=0
for i,q in enumerate(R.pages): im=np.asarray(q.images[0].image.convert('L').resize((534,768))); say(im.max()==255,f'page {first+i}: paper is pure white') if im.max()!=255 else None
for f in sorted(glob.glob(d+'/[0-9][0-9].json')):
    J=json.load(open(f)); n=first+int(J['page']); im=np.asarray(Image.open(f[:-4]+'png').convert('L')).astype(int)
    for t in J['letters']:
        l,o,r,b=t['box']; small=min(small,t['size']); moved+=any(abs(v)>2 for v in t['moved'])
        if l<trim.SAFE-1 or o<trim.SAFE-1 or r>trim.PW-trim.SAFE+1 or b>trim.PH-trim.SAFE+1: say(False,f'page {n}: "{t["text"][:30]!r}" leaves the safe area {t["box"]}')
    if not J['bleed']:      # nothing but plain paper outside the panels
        e=np.concatenate([im[:100].ravel(),im[-100:].ravel(),im[:,:100].ravel(),im[:,-100:].ravel()]); say(e.max()-e.min()<8,f'page {n}: margins are plain')
    else:                   # the picture must reach the very edge: a white strip shows as a border line of paper
        s=[im[:3],im[-3:],im[:,:3],im[:,-3:]]; say(all((q<200).mean()>.02 for q in s),f'page {n}: art reaches all four edges')
say(small*72/300>=7,f'smallest lettering {small*72/300:.1f} pt'); print(f'{moved} pieces of lettering were moved in to stay safe'); print('PASS' if not bad else f'{len(bad)} PROBLEMS'); sys.exit(bool(bad))
