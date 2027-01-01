#!/bin/bash
# strip3.sh AD ids... : 5 pictures a second at 320x180, three shots at once, one contact sheet per shot in out/AD/strip/
cd ~/w; export AD=$1; shift; mkdir -p log out/$AD/strip
printf '%s\n' "$@" | xargs -P3 -I{} sh -c 'A=$(python -c "import bpy,sys; sys.path.insert(0,\"film\")
from shots import SHOTS
s=[x for x in SHOTS if x[\"id\"]==\"{}\"][0][\"s\"]; print(\",\".join(str(round(i/5+.02,2)) for i in range(int(s*5+.5))))" 2>/dev/null | tail -1); timeout 500 python film/film.py draft --shot {} --at $A --res 320x180 --out out/$AD/st --threads 2 > log/s_${AD}_{}.log 2>&1 || echo FAIL {} $(grep -a "Error\|line" log/s_${AD}_{}.log | tail -3)'
python - $AD "$@" <<'P'
import sys,glob; from PIL import Image
a=sys.argv[1]
for s in sys.argv[2:]:
    F=sorted(glob.glob(f'out/{a}/st/draft/{s}/0*.png')); C=6; o=Image.new('RGB',(320*C,180*((len(F)+C-1)//C)))
    for i,f in enumerate(F): o.paste(Image.open(f).convert('RGB'),(320*(i%C),180*(i//C)))
    o.save(f'out/{a}/strip/{s}.jpg',quality=85)
P
