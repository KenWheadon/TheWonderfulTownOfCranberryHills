# strip.sh ids... : 6 pictures a second at 320x180, three shots at once, then one contact sheet per shot in out/strip/
cd ~/w; mkdir -p log out/strip; printf '%s\n' "$@" | xargs -P3 -I{} sh -c 'rm -rf strip/draft/{}; A=$(.venv/bin/python -c "import bpy,sys; sys.path.insert(0,\"film\")
from shots import SHOTS
s=[x for x in SHOTS if x[\"id\"]==\"{}\"][0][\"s\"]; print(\",\".join(str(round(i/6+.02,2)) for i in range(int(s*6))))" 2>/dev/null | tail -1); timeout 400 .venv/bin/python film/film.py draft --shot {} --at $A --res 320x180 --out strip --threads 2 > log/s_{}.log 2>&1 || echo FAIL {} $(grep -a "Error\|line" log/s_{}.log | tail -3)'
.venv/bin/python - "$@" <<'P'
import sys,glob; from PIL import Image
for s in sys.argv[1:]:
    F=sorted(glob.glob(f'strip/draft/{s}/0*.png')); C=5; o=Image.new('RGB',(320*C,180*((len(F)+C-1)//C)))
    for i,f in enumerate(F): o.paste(Image.open(f).convert('RGB'),(320*(i%C),180*(i//C)))
    o.save(f'out/strip/{s}.jpg',quality=85)
P
