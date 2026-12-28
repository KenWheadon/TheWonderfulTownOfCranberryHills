#!/bin/bash
# join.sh: check every picture is there, add the title, and make the movie with its sound
cd ~/w && venv/bin/python - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
L=[];bad=0; os.makedirs('out/title',exist_ok=True); FP='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S02':
        for i in range(16,n):
            a=min(1,(i-16)/6); im=Image.open(f[i]).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); k=1+.25*(1-a); F=ImageFont.truetype(FP,int(78*k)); d.text((432,408),'PORTABLE',font=F,anchor='mm',fill=(255,240,210,int(255*a)),stroke_width=5,stroke_fill=(20,16,14,int(235*a))); q=f'out/title/{i+1:04d}.png'; Image.alpha_composite(im,o).convert('RGB').save(q,compress_level=1); f[i]=q
    L+=f
print(len(L),'pictures',len(L)/24,'s'); open('out/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\nduration {1/24:.8f}\n" for x in L)); sys.exit(bad)
P
ffmpeg -v error -y -r 24 -f concat -safe 0 -i out/list.txt -i out/mix.wav -vf fps=24,format=yuv420p -c:v libx264 -crf 17 -preset slow -c:a aac -b:a 192k -movflags +faststart -shortest out/portable-draft.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 out/portable-draft.mp4
