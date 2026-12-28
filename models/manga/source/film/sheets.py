"""sheets.py PAGES_DIR OUT_DIR : the finished pages at print size (300 dpi, with bleed), in few colours so the files stay small. For the repository, a new binding or a poster"""
import sys,os,glob
from PIL import Image
INK,PAPER,RED,BLUE=(9,9,9),(255,255,255),(226,52,38),(24,98,222); N=10
mix=lambda a,b:[tuple(round(p+(q-p)*i/N) for p,q in zip(a,b)) for i in range(N+1)]
COL=list(dict.fromkeys(mix(INK,PAPER)+mix(INK,RED)+mix(RED,PAPER)+(mix(INK,BLUE)+mix(BLUE,PAPER) if '--blue' in sys.argv else []))); pal=Image.new('P',(1,1)); pal.putpalette([v for q in COL for v in q]+list(PAPER)*(256-len(COL)))
os.makedirs(sys.argv[2],exist_ok=True)
for f in sorted(glob.glob(sys.argv[1]+'/[0-9]*.png')): Image.open(f).convert('RGB').quantize(palette=pal,dither=0).save(os.path.join(sys.argv[2],os.path.basename(f)),compress_level=9,dpi=(300,300))
