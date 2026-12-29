#!/bin/bash
# join.sh: check that every picture is there, add the spit on the lens and the words, and make the movie twice: the full one and a phone copy under 15 MB
cd ~/w && .venv/bin/python - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,'film')
from shots import SHOTS
from supers import draw
from lensspit import on_glass
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
os.makedirs('out/seq',exist_ok=True); [os.remove('out/seq/'+x) for x in os.listdir('out/seq')]; J=[]; bad=0
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/hd/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1
    J+=[(s,i,x) for i,x in enumerate(f)]
if bad: sys.exit(1)
def one(a):
    k,(s,i,x)=a; t=i/24; im=Image.open(x).convert('RGB')
    if 'glass' in s: im=on_glass(im,t-s['glass'])
    draw(im,s.get('sup') or [],t).save(f'out/seq/{k:05d}.png',compress_level=1)
list(ThreadPoolExecutor(4).map(one,enumerate(J))); print(len(J),'pictures',len(J)/24,'s')
P
N=$(ls out/seq | wc -l); X="-frames:v $N -vf format=yuv420p -c:v libx264 -preset slow"
ffmpeg -v error -y -framerate 24 -i out/seq/%05d.png -i out/mix.wav $X -crf 15 -c:a aac -b:a 256k -movflags +faststart out/tonys-pizza-commercial.mp4
ffmpeg -v error -y -framerate 24 -i out/seq/%05d.png -i out/mix.wav $X -crf 21 -maxrate 5M -bufsize 8M -c:a aac -b:a 160k -movflags +faststart out/tonys-pizza-commercial-phone.mp4
for o in out/tonys-pizza-commercial*.mp4; do echo $o; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $o; done
