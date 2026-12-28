#!/bin/bash
# join.sh: check frame counts, add the title to S01 and the end card to S26, and mux the soundtrack
cd "${FILM_WORK:-~/w}"; ~/w/venv/bin/python - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,os.path.expanduser('~/w/bowl'))
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
fp='/usr/share/fonts/opentype/inter/Inter-Black.otf'; fp=fp if os.path.exists(fp) else fp.replace('Black','Bold'); bad=0; L=[]; os.makedirs('out/title',exist_ok=True)
CARD=dict(S01=('THE BOWL',30,100,84,(250,232,190)),S26=('CHIP BOWL',50,999,84,(250,232,190)))
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id'] in CARD:
        tx,a0,a1,sz,col=CARD[s['id']]
        for i in range(a0,min(a1,n)):
            a=min(1,(i-a0)/5,(a1-i)/10); im=Image.open(f[i]).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); z=sz*(1+.5*max(0,1-(i-a0)/5))
            d.text((384,216),tx,font=ImageFont.truetype(fp,z),anchor='mm',fill=(*col,int(255*a)),stroke_width=7,stroke_fill=(110,14,12,int(255*a)))
            q=f"out/title/{s['id']}_{i+1:04d}.png"; Image.alpha_composite(im,o).convert('RGB').save(q,compress_level=1); f[i]=q
    L+=f
print(len(L),'frames',len(L)/24,'s'); open('out/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\nduration {1/24:.8f}\n" for x in L)); sys.exit(bad)
P
ffmpeg -v error -y -r 24 -f concat -safe 0 -i out/list.txt -i out/mix.wav -vf fps=24,format=yuv420p -c:v libx264 -crf ${CRF:-21} -preset slow -c:a aac -b:a 160k -movflags +faststart -shortest out/draft.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 out/draft.mp4; ls -l out/draft.mp4
