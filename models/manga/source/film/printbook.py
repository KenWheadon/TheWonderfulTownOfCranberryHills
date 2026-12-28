"""printbook.py OUT.pdf TITLE FIRSTPAGE pages_dir : binds finished print pages into one PDF at 7.125 x 10.25 in (7 x 10 with bleed), 300 dpi, no resizing. A chapter with an odd number of pages gets a bonus page at the end, so the next one starts on the right"""
import sys,os,io,glob,img2pdf,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
import trim
INK,PAPER,RED,BLUE=(9,9,9),(255,255,255),(226,52,38),(24,98,222); N=20
mix=lambda a,b:[tuple(round(p+(q-p)*i/N) for p,q in zip(a,b)) for i in range(N+1)]
COL=list(dict.fromkeys(mix(INK,PAPER)+mix(INK,RED)+mix(RED,PAPER)))      # the page's own colours, exact, and the soft edges between them: paper stays pure white, so the printer lays no grey on it
CB=list(dict.fromkeys(COL+mix(INK,BLUE)+mix(BLUE,PAPER)+mix(BLUE,RED)))      # Melikoi's pages (chapter 5) also have his blue
def one(f):
    im=Image.open(f).convert('RGB'); assert im.size==(trim.PW,trim.PH),(f,im.size); px=np.asarray(im); C=CB if (px==BLUE).all(2).sum()>50 else COL; pal=Image.new('P',(1,1)); c=[v for q in C for v in q]; pal.putpalette(c+list(PAPER)*(256-len(C)))
    b=io.BytesIO(); im.quantize(palette=pal,dither=0).save(b,'PNG',compress_level=9,dpi=(300,300)); return b.getvalue()
out,title,first,d=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; F=sorted(f for f in glob.glob(d+'/*.png') if os.path.basename(f)[:-4].isdigit())
if len(F)%2: n=first+len(F); q=f'{d}/bonus-{n}.png'; import bonus; bonus.make(n,q); F.append(q); print('odd page count: bonus page added as page',n)
with ThreadPoolExecutor(4) as e: P=list(e.map(one,F))
sz=[img2pdf.in_to_pt(v) for v in trim.FILE_IN]; open(out,'wb').write(img2pdf.convert(P,layout_fun=img2pdf.get_layout_fun(sz),title=title,author='Ken Wheadon')); print(len(P),'pages, book pages',first,'to',first+len(P)-1,round(os.path.getsize(out)/1e6,1),'MB')
