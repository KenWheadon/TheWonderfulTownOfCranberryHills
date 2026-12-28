#!/bin/bash
# join.sh: check frame counts, add the title to S01, and mux the soundtrack
cd ~/w; ~/w/.venv/bin/python - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,'rug2')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
import glob
bad=0; L=[]
fp=[f for f in glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True) if 'Oblique' not in f and 'Italic' not in f and 'Mono' not in f][0]
os.makedirs('out2/title',exist_ok=True)
for s in SHOTS:
    n=round(s['s']*24); f=[f"out2/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]
    m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S01':
        for i in range(min(n,72)):
            a=min(1,i/10,(71-i)/14); im=Image.open(f[i]).convert('RGB'); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o)
            for t,z,y in (('RUG PULL 2',58,334),('The Dip',28,392)):
                F=ImageFont.truetype(fp,z); d.text((215,y),t,font=F,anchor='ma',fill=(255,244,220,int(255*a)),stroke_width=3,stroke_fill=(20,16,14,int(230*a)))
            q=f'out2/title/{i+1:04d}.png'; Image.alpha_composite(im.convert('RGBA'),o).convert('RGB').save(q,compress_level=1); f[i]=q
    L+=f
print(len(L),'frames',len(L)/24,'s')
open('out2/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\nduration {1/24:.8f}\n" for x in L))
sys.exit(bad)
P
ffmpeg -v error -y -r 24 -f concat -safe 0 -i out2/list.txt -i out2/mix.wav -vf fps=24,format=yuv420p -c:v libx264 -crf 16 -preset medium -c:a aac -b:a 192k -movflags +faststart -shortest out2/draft.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 out2/draft.mp4
