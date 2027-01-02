#!/bin/bash
# join.sh NAME : check that every picture is there, add the big words, and make the movie twice: the full one and a phone copy
cd "$(dirname "$0")/.."; PY=${PY:-python}; O=out; $PY - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,'film')
from shots import SHOTS
from supers import draw
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
O='out/seq/'; os.makedirs(O,exist_ok=True); J=[]; bad=0
for f in os.listdir(O): os.remove(O+f)
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1
    J+=[(s,i,x) for i,x in enumerate(f)]
if bad: sys.exit(1)
def one(a):
    k,(s,i,x)=a; draw(Image.open(x).convert('RGB'),s.get('sup') or [],i/24).save(f'{O}{k:05d}.png',compress_level=1)
list(ThreadPoolExecutor(4).map(one,enumerate(J))); open('out/n','w').write(str(len(J))); print(len(J),'pictures',len(J)/24,'s')
P
N=$(cat $O/n); X="-frames:v $N -vf format=yuv420p -c:v libx264 -preset slow"
ffmpeg -v error -y -framerate 24 -i $O/seq/%05d.png -i $O/mix.wav $X -crf 15 -c:a aac -b:a 256k -movflags +faststart $O/$1.mp4
ffmpeg -v error -y -framerate 24 -i $O/seq/%05d.png -i $O/mix.wav $X -crf 21 -maxrate 5M -bufsize 8M -c:a aac -b:a 160k -movflags +faststart $O/$1-phone.mp4
for o in $O/$1*.mp4; do echo $o; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $o; done
