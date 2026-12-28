#!/bin/bash
# join.sh: check frame counts, add the title to S01, and mux the soundtrack
cd "${FILM_WORK:-~/w}"; ~/w/.venv/bin/python - "$OLDPWD" <<'P' || exit 1
import bpy,sys,os,glob; sys.path.insert(0,os.path.expanduser('~/w/tandem'))
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
fp='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; bad=0; L=[]; os.makedirs('out/title',exist_ok=True)
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S01':
        for i in range(8,84):
            a=min(1,(i-8)/10,(83-i)/12); im=Image.open(f[i]).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o)
            d.text((290,42),'TANDEM',font=ImageFont.truetype(fp,84),anchor='ma',fill=(255,214,74,int(255*a)),stroke_width=4,stroke_fill=(40,24,10,int(230*a)))
            q=f"out/title/{i+1:04d}.png"; Image.alpha_composite(im,o).convert('RGB').save(q,compress_level=1); f[i]=q
    L+=f
print(len(L),'frames',len(L)/24,'s'); open('out/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\nduration {1/24:.8f}\n" for x in L)); sys.exit(bad)
P
ffmpeg -v error -y -r 24 -f concat -safe 0 -i out/list.txt -i out/mix.wav -vf fps=24,format=yuv420p -c:v libx264 -crf ${CRF:-20} -preset slow -c:a aac -b:a 160k -movflags +faststart -shortest out/draft.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 out/draft.mp4; ls -l out/draft.mp4
