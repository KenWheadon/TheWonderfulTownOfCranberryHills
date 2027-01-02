#!/bin/bash
# cs.sh OUT.jpg : all board pictures on one sheet
${PY:-python} - "$1" "${2:-3}" <<'P'
import glob,sys
from PIL import Image,ImageDraw
L=sorted(glob.glob('~/w/out/board/S*/*.png')); 
if len(sys.argv)>3: pass
C=int(sys.argv[2]); W=660; h=371; im=Image.new('RGB',(C*W,-(-len(L)//C)*h))
for i,f in enumerate(L): a=Image.open(f).convert('RGB').resize((W,h)); ImageDraw.Draw(a).text((6,4),f[-12:-4],fill=(255,0,0)); im.paste(a,(i%C*W,i//C*h))
im.save(sys.argv[1],quality=88)
P
