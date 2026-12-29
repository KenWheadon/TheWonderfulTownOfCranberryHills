"""screenbook.py OUT.pdf TITLE pages_dir [BOOK] : the print pages cut to their trimmed size (7 x 10 in) at 200 dpi, for reading on a screen"""
import sys,io,glob,os,img2pdf
from PIL import Image
import trim
INK,PAPER,RED,BLUE=(9,9,9),(255,255,255),(226,52,38),(24,98,222); B=sys.argv[4] if len(sys.argv)>4 else ''; N=20      # the same colours as printbook.py
mix=lambda a,b:[tuple(round(p+(q-p)*i/N) for p,q in zip(a,b)) for i in range(N+1)]
COL=list(dict.fromkeys(mix(INK,PAPER)+mix(INK,RED)+mix(RED,PAPER)+(mix(INK,BLUE)+mix(BLUE,PAPER)+mix(BLUE,RED) if B in('5','9','fp') else []))); pal=Image.new('P',(1,1)); pal.putpalette([v for q in COL for v in q]+list(PAPER)*(256-len(COL)))
F=sorted(f for f in glob.glob(sys.argv[3]+'/*.png') if os.path.basename(f)[:-4].isdigit()); P=[]
for f in F:
    im=Image.open(f).convert('RGB').crop([round(v) for v in trim.cut(trim.FIRST[B]+int(os.path.basename(f)[:-4]))]).resize((1400,2000),Image.LANCZOS); b=io.BytesIO(); im.quantize(palette=pal,dither=0).save(b,'PNG',compress_level=9); P.append(b.getvalue())
open(sys.argv[1],'wb').write(img2pdf.convert(P,layout_fun=img2pdf.get_layout_fun((img2pdf.in_to_pt(7),img2pdf.in_to_pt(10))),title=sys.argv[2],author='Ken Wheadon')); print(len(P),'pages',round(os.path.getsize(sys.argv[1])/1e6,1),'MB')
