cd ~/w; one(){ s=$1; d=$2; a=$(python3 -c "print(','.join(str(round(i/4,3)) for i in range(int($d*4))))"); rm -rf t/strip/board/$s; venv/bin/python film/film.py board --shot $s --at $a --res 320x180 --spp 4 --threads 2 --out ~/w/t/strip > log/s_$s.log 2>&1 || echo FAIL $s; }; export -f one
L=$(venv/bin/python -c "
import bpy,sys; sys.path.insert(0,'film')
from shots import SHOTS
w=sys.argv[1:]
for s in sorted(SHOTS,key=lambda s:-s['s']):
    if not w or s['id'] in w: print(s['id'],s['s'])" "$@")
echo "$L" | xargs -P3 -L1 bash -c 'one $0 $1'
venv/bin/python - $(echo "$L"|cut -d' ' -f1|sort) <<'P'
import bpy,glob,sys
from PIL import Image,ImageDraw
ims=[]
for s in sys.argv[1:]:
    F=sorted(glob.glob(f'~/w/t/strip/board/{s}/*.png')); n=7; w,h=256,144; o=Image.new('RGB',(n*w,-(-len(F)//n)*h))
    for k,f in enumerate(F): im=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((3,2),f'{s} {(int(f[-8:-4])-1)/24:.2f}'); o.paste(im,(k%n*w,k//n*h))
    ims.append(o)
for g in range(0,len(ims),3):
    q=ims[g:g+3]; o=Image.new('RGB',(7*256,sum(i.height for i in q))); y=0
    for i in q: o.paste(i,(0,y)); y+=i.height
    o.save(f'~/w/t/strip_{g//3}.png'); print(g//3,o.size)
P
