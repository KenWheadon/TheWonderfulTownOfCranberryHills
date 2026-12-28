#!/bin/bash
# look.sh W SHOT:times ... : quick test frames, 4 at a time, laid out on one sheet
cd ~/w/rugn; rm -rf ~/w/t/look; mkdir -p ~/w/t/look ~/w/t/log
one(){ s=${1%%:*}; a=${1#*:}; [ "$a" = "$1" ] && a="" || a="--at $a"; ~/w/venv/bin/python film.py board --shot $s $a --res ${LR:-640x360} --spp ${LS:-6} --out ~/w/t/look >~/w/t/log/lk_$s.txt 2>&1 || { echo FAIL $s; grep -A30 Traceback ~/w/t/log/lk_$s.txt | tail -8; }; }; export -f one
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {}'
~/w/venv/bin/python - <<'P'
import glob,os
from PIL import Image,ImageDraw
L=sorted(glob.glob(os.path.expanduser('~/w/t/look/board/*/*.png'))); 
if L:
    w,h=Image.open(L[0]).size; C=int(os.environ.get("LC",2 if len(L)<9 else 3)); k=min(1,1500/(C*w)); w,h=int(w*k),int(h*k); im=Image.new('RGB',(C*w,(len(L)+C-1)//C*h))
    for i,f in enumerate(L): q=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(q).text((5,4),'/'.join(f.split('/')[-2:]),fill=(0,255,0)); im.paste(q,(i%C*w,i//C*h))
    im.save(os.path.expanduser('~/w/t/look.jpg'),quality=88)
P
