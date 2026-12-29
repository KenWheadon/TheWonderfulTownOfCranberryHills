#!/bin/bash
# join.sh: check every picture is there, add the title, the second of black and the sound, and make the movie
cd ~/w && "${PY:-python3}" - <<'P' || exit 1
import sys,os,shutil; sys.path.insert(0,'film')
from film import SHOTS
from PIL import Image,ImageDraw,ImageFont
L=[];bad=0; os.makedirs('out/title',exist_ok=True); fp='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/final/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S01':
        for i in range(n):
            t=i/24; a=min(1,max(0,(t-.15)/.25)); 
            if a<=0: continue
            im=Image.open(f[i]).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); d.text((196,34),'LUNCH RUN',font=ImageFont.truetype(fp,60),anchor='ma',fill=(255,214,74,int(255*a)),stroke_width=4,stroke_fill=(40,24,10,int(230*a))); q=f'out/title/{i+1:04d}.png'; Image.alpha_composite(im,o).convert('RGB').save(q,compress_level=1); f[i]=q
    L+=f[s.get('skip',0):]
Image.new('RGB',(768,432)).save('out/title/black.png'); L+=['out/title/black.png']*24
print(len(L),'pictures',len(L)/24,'s')
if not bad: shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=out/lunch-run.mp4; NF=$(ls out/seq | wc -l); BR=${BR:-2300}
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf format=yuv420p -c:v libx264 -preset slow -profile:v high -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 160k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
