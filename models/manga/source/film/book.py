"""book.py OUT.pdf TITLE pages_dir [pages_dir..] : binds the finished pages into one PDF, 16 colours a page so the dots stay sharp"""
import sys,io,os,glob,img2pdf,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
def one(f):
    im=Image.open(f).convert('RGB').resize((1600,2320),Image.LANCZOS); pal=Image.new('P',(1,1)); c=[]
    for a in range(6): v=round(9+246*a/5); c+=[v,v,v]
    for a in range(1,6): c+=[round(9+(226-9)*a/5),round(9+(52-9)*a/5),round(9+(38-9)*a/5)]
    for a in range(1,6): c+=[round(226+(255-226)*a/5),round(52+(255-52)*a/5),round(38+(255-38)*a/5)]
    a=np.asarray(im.resize((400,580))).astype(int); blue=((a[...,2]-a[...,0])>70).mean()>.0002      # chapter 5 has a second colour
    if blue:
        for a in range(1,6): c+=[round(9+(24-9)*a/5),round(9+(98-9)*a/5),round(9+(222-9)*a/5)]
        for a in range(1,6): c+=[round(24+(255-24)*a/5),round(98+(255-98)*a/5),round(222+(255-222)*a/5)]
    pal.putpalette(c+c[:3]*((768-len(c))//3)); q=im.quantize(palette=pal,dither=0); b=io.BytesIO(); q.save(b,'PNG',compress_level=9,**({} if blue else dict(bits=4))); return b.getvalue()
F=[f for d in sys.argv[3:] for f in sorted(glob.glob(d+'/*.png'))]
with ThreadPoolExecutor(3) as e: P=list(e.map(one,F))
open(sys.argv[1],'wb').write(img2pdf.convert(P,layout_fun=img2pdf.get_layout_fun((img2pdf.in_to_pt(6.9),img2pdf.in_to_pt(10))),title=sys.argv[2],author='Ken Wheadon')); print(len(P),'pages',round(os.path.getsize(sys.argv[1])/1e6,1),'MB')
