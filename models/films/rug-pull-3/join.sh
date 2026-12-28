#!/bin/bash
# join.sh: check frame counts, add the title to S01, and mux the soundtrack
cd ~/w; ~/w/.venv/bin/python - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,'rug3')
from shots import SHOTS
import grade as G
from PIL import Image,ImageDraw,ImageFont
import glob
bad=0; L=[]
fp=[f for f in glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True) if 'Oblique' not in f and 'Italic' not in f and 'Mono' not in f][0]
os.makedirs('out3/title',exist_ok=True)
for s in SHOTS:
    n=round(s['s']*24); f=[f"out3/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]
    m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S01' or s.get('set')=='chamber' or 'dim' in s:
        os.makedirs(f"out3/fin/{s['id']}",exist_ok=True)
        for i in range(n):
            im=G.grade(Image.open(f[i]).convert('RGB'),s,i/24)
            if s['id']=='S01' and i<76:
                a=min(1,i/10,(75-i)/14); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o)
                for t,z,y in (('RUG PULL 3',58,334),('The Omega Thread',28,392)): d.text((215,y),t,font=ImageFont.truetype(fp,z),anchor='ma',fill=(255,244,220,int(255*a)),stroke_width=3,stroke_fill=(20,16,14,int(230*a)))
                im=Image.alpha_composite(im.convert('RGBA'),o).convert('RGB')
            q=f"out3/fin/{s['id']}/{i+1:04d}.png"; im.save(q,compress_level=1); f[i]=q
    L+=f
print(len(L),'frames',len(L)/24,'s')
open('out3/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\nduration {1/24:.8f}\n" for x in L))
sys.exit(bad)
P
ffmpeg -v error -y -r 24 -f concat -safe 0 -i out3/list.txt -vf fps=24,format=yuv420p -c:v libx264 -b:v 1640k -maxrate 5000k -bufsize 8000k -preset slow -pass 1 -passlogfile t/pass -an -f mp4 /dev/null
ffmpeg -v error -y -r 24 -f concat -safe 0 -i out3/list.txt -i out3/mix.wav -vf fps=24,format=yuv420p -c:v libx264 -b:v 1640k -maxrate 5000k -bufsize 8000k -preset slow -pass 2 -passlogfile t/pass -c:a aac -b:a 160k -movflags +faststart -shortest out3/draft.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 out3/draft.mp4
