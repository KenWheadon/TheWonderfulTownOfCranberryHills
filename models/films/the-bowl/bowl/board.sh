#!/bin/bash
# board.sh RES SPP SHOTS...: storyboard pictures, 3 shots at a time
cd "$(dirname "$0")"; export R=$1 S=$2; shift 2; mkdir -p ~/w/t/log; for s in "$@"; do rm -rf ~/w/out/board/$s; done
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c '~/w/venv/bin/python film.py board --shot {} --res $R --spp $S > ~/w/t/log/b_{}.txt 2>&1 || (echo FAIL {}; grep -v "^  *[~^]*$" ~/w/t/log/b_{}.txt | tail -n 4)'
grep -h "^built" $(printf "~/w/t/log/b_%s.txt " "$@") | tr '\n' ' '
~/w/venv/bin/python - "$@" <<'P'
import sys,glob
from PIL import Image,ImageDraw
L=[(s,f) for s in sys.argv[1:] for f in sorted(glob.glob(f'~/w/out/board/{s}/*.png'))]
for p in range(0,len(L),9):
    im=Image.new('RGB',(3*640,3*360))
    for k,(s,f) in enumerate(L[p:p+9]): im.paste(Image.open(f).convert('RGB').resize((640,360)),(k%3*640,k//3*360)); ImageDraw.Draw(im).text((k%3*640+8,k//3*360+6),s,fill=(255,255,0))
    im.save(f'~/w/t/bd{p//9}.jpg',quality=88)
P
