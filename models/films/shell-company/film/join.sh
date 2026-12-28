#!/bin/bash
# join.sh: check every picture is there, add the title, and make the movie with its sound
cd ~/w && venv/bin/python - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
L=[];bad=0; os.makedirs('out/title',exist_ok=True); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def over(src,dst,draw):
    im=Image.open(src).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); draw(ImageDraw.Draw(o),*im.size); Image.alpha_composite(im,o).convert('RGB').save(dst,compress_level=1)
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    for i in range(n):
        t=i/24; q=f"out/title/{s['id']}_{i+1:04d}.png"; hit=[x for x in s.get('sub',[]) if x[1]<=t<x[2]]
        if hit:
            x,a,b=hit[0]; al=min(1,(t-a)/.15,(b-t)/.15+.01); F=ImageFont.truetype(I%'Medium',23); over(f[i],q,lambda d,W,H:d.text((W/2,H-38),f'[{x}]',font=F,anchor='mm',fill=(255,255,255,int(255*al)),stroke_width=3,stroke_fill=(10,10,12,int(230*al)))); f[i]=q
        if s['id']=='S01' and 1.0<=t<2.9:
            al=min(1,(t-1.0)/.12,(2.9-t)/.15); F=ImageFont.truetype(I%'ExtraBold',62); over(f[i],q,lambda d,W,H:d.text((W/2,60),'SHELL COMPANY',font=F,anchor='mm',fill=(255,214,70,int(255*al)),stroke_width=5,stroke_fill=(90,30,10,int(240*al)))); f[i]=q
    L+=f
print(len(L),'pictures',len(L)/24,'s'); open('out/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\nduration {1/24:.8f}\n" for x in L)); sys.exit(bad)
P
ffmpeg -v error -y -r 24 -f concat -safe 0 -i out/list.txt -i out/mix.wav -vf fps=24,format=yuv420p -c:v libx264 -crf 17 -preset slow -af volume=-1dB,alimiter=limit=.72:level=0 -c:a aac -b:a 192k -movflags +faststart -shortest out/shell-company-draft.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 out/shell-company-draft.mp4
