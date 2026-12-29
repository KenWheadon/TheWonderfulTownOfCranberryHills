#!/bin/bash
# join.sh: check that every picture is there, put the words on, and make the movie with its sound
cd ~/w && python3 - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,'film')
from shots import SHOTS
from supers import draw
from PIL import Image,ImageDraw,ImageFont
os.makedirs('out/seq',exist_ok=True); [os.remove('out/seq/'+x) for x in os.listdir('out/seq')]; J=[]; bad=0
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1
    J+=[(s,i,x) for i,x in enumerate(f)]
if bad: sys.exit(1)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',15)
for k,(s,i,x) in enumerate(J):
    im=draw(Image.open(x).convert('RGB'),s.get('sup') or [],i/24)
    if s is SHOTS[-1] and i>=12: ImageDraw.Draw(im).text((1264,14),'Motion data: mocap.cs.cmu.edu, NSF EIA-0196217',font=F,anchor='ra',fill=(235,228,215),stroke_width=2,stroke_fill=(20,8,6))
    im.save(f'out/seq/{k:05d}.png',compress_level=1)
print(len(J),'pictures',len(J)/24,'s')
P
N=$(ls out/seq | wc -l); O=out/farty-boys-promo.mp4
ffmpeg -v error -y -framerate 24 -i out/seq/%05d.png -i out/mix.wav -frames:v $N -vf format=yuv420p -c:v libx264 -preset slow -crf 17 -c:a aac -b:a 192k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
