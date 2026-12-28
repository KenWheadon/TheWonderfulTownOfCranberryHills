#!/bin/bash
# join.sh: check every picture is there, add title and end card, and make the movie with its sound
cd ~/w && venv/bin/python - <<'P' || exit 1
import bpy,sys,os,shutil; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
L=[];bad=0; os.makedirs('out/title',exist_ok=True); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def over(src,dst,draw):
    im=Image.open(src).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); draw(ImageDraw.Draw(o),*im.size); Image.alpha_composite(im,o).convert('RGB').save(dst,compress_level=1)
Image.new('RGB',(768,432)).save('out/title/black.png')
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]
    if 'black' in s: f=[x if i/24<s['black'] else 'out/title/black.png' for i,x in enumerate(f)]
    m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S01':
        for i in range(n):
            t=i/24
            if .5<=t<4.2: al=min(1,(t-.5)/.4,(4.2-t)/.4); q=f"out/title/S01_{i+1:04d}.png"; F=ImageFont.truetype(I%'ExtraBold',66); over(f[i],q,lambda d,W,H:d.text((W/2,H-62),'THE CUT',font=F,anchor='mm',fill=(255,232,196,int(255*al)),stroke_width=4,stroke_fill=(90,14,8,int(230*al)))); f[i]=q
    L+=f
B=ImageFont.truetype(I%'ExtraBold',54); R=ImageFont.truetype(I%'Medium',15)
for i in range(round(3.4*24)):
    t=i/24; al=max(0,min(1,(t-.35)/.15)); q=f'out/title/end_{i:03d}.png'; over('out/title/black.png',q,lambda d,W,H:(d.text((W/2,H/2-14),'THE CUT',font=B,anchor='mm',fill=(255,232,196,int(255*al))),d.text((W/2,H-34),'Motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.',font=R,anchor='mm',fill=(170,160,150,int(255*al))))); L.append(q)
print(len(L),'pictures',len(L)/24,'s')
if not bad:
    shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=out/the-cut-draft.mp4; NF=$(ls out/seq | wc -l); BR=$(python3 -c "print(int(18.6*8e6/($NF/24)/1000-133))"); echo "$NF pictures at $BR kbit/s"
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf format=yuv420p -c:v libx264 -preset slow -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 128k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
