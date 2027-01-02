#!/bin/bash
# strip.sh S01 ... : movement strips, 6 small pictures a second, one sheet per shot in out/strip
cd "$(dirname "$0")"; for s in "$@"; do rm -rf ../out/test/$s; done; mkdir -p ../out/strip
printf '%s\n' "$@" | xargs -P4 -I{} sh -c "${PY:-python} film.py test --shot {} --every 4 --threads 1 > ../log/t{}.txt 2>&1"; grep -A14 FAILED ../log/tS*.txt | grep -E "FAILED|Error|acts.py"
${PY:-python} - "$@" <<'P'
import sys,glob
from PIL import Image,ImageDraw
for s in sys.argv[1:]:
    L=sorted(glob.glob(f'../out/test/{s}/*.png')); C=5; W,H=384,216; im=Image.new('RGB',(C*W,-(-len(L)//C)*H))
    for i,f in enumerate(L): a=Image.open(f).convert('RGB'); ImageDraw.Draw(a).text((4,2),'%.2f'%((int(f[-8:-4])-1)/24),fill=(255,0,0)); im.paste(a,(i%C*W,i//C*H))
    if L: im.save(f'../out/strip/{s}.jpg',quality=85)
P
