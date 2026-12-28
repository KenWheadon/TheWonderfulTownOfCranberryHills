#!/bin/bash
# look.sh SHOT[:t1,t2] ... : quick stills, three at a time
cd ~/w/film; one(){ s=${1%%:*}; a=${1#*:}; [ "$a" = "$1" ] && x= || x="--at $a"; rm -rf ~/w/look/board/$s; ~/w/venv/bin/python film.py board --shot $s $x --res ${RES:-640x360} --spp ${SPP:-8} --out ~/w/look >~/w/t/log/look_$s.txt 2>&1; grep -E "Error|error:|line [0-9]+, in" ~/w/t/log/look_$s.txt | grep -v 'AttributeError: .NoneType' | tail -4; }; export -f one
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
~/w/venv/bin/python - "$@" <<'P'
import sys,glob,os
from PIL import Image,ImageDraw
F=[f for a in sys.argv[1:] for f in sorted(glob.glob(os.path.expanduser(f"~/w/look/board/{a.split(':')[0]}/*.png")))]; n=2 if len(F)<9 else 3; w,h=640,360
if F:
    o=Image.new('RGB',(n*w,-(-len(F)//n)*h))
    for i,f in enumerate(F): im=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((6,4),f.split('/')[-2]+' '+f[-8:-4],fill='white'); o.paste(im,(i%n*w,i//n*h))
    o.save(os.path.expanduser('~/w/t/look.png')); print(o.size)
P
