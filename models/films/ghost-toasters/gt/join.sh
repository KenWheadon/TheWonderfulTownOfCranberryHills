#!/bin/bash
# join.sh: check frame counts, add the title to S01, and mux the soundtrack
cd "${FILM_WORK:-~/w}"; ~/w/.venv/bin/python - "$OLDPWD" <<'P' || exit 1
import bpy,sys,os,glob; sys.path.insert(0,os.path.expanduser('~/w/gt'))
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
fp='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; bad=0; L=[]; os.makedirs('out/title',exist_ok=True)
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S03':
        F1=ImageFont.truetype(fp,92); lay=Image.new('RGBA',(768,432),(0,0,0,0)); d=ImageDraw.Draw(lay)
        d.text((384,14),'GHOST TOASTERS',font=ImageFont.truetype(fp,78),anchor='ma',fill=(255,196,40,255),stroke_width=5,stroke_fill=(70,10,6,255))
        for i in range(10,92):
            a=min(1,(i-10)/3,(91-i)/10); im=Image.open(f[i]).convert('RGBA'); k=1+.5*max(0,1-(i-10)/5)**2; o=lay
            if k>1.001: w,h=int(768*k),int(432*k); q=lay.resize((w,h)); x=(w-768)//2; y=int(55*(k-1)); o=q.crop((x,y,x+768,y+432))
            if a<1: o=o.copy(); o.putalpha(o.getchannel('A').point(lambda v:int(v*a)))
            q=f"out/title/{i+1:04d}.png"; Image.alpha_composite(im,o).convert('RGB').save(q,compress_level=1); f[i]=q
    L+=f
print(len(L),'frames',len(L)/24,'s'); open('out/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\nduration {1/24:.8f}\n" for x in L)); sys.exit(bad)
P
# two passes, sized to stay under 20 MB
BR=${BR:-1750k}; for p in 1 2; do ffmpeg -v error -y -r 24 -f concat -safe 0 -i out/list.txt $([ $p = 2 ] && echo "-i out/mix.wav") -fps_mode passthrough -frames:v $(grep -c ^file out/list.txt) -vf format=yuv420p -c:v libx264 -b:v $BR -preset slow -pass $p -passlogfile out/2pass $([ $p = 1 ] && echo "-an -f null /dev/null" || echo "-c:a aac -b:a 160k -movflags +faststart out/draft.mp4"); done
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 out/draft.mp4; ls -l out/draft.mp4
