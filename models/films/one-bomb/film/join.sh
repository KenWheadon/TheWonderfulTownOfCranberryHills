#!/bin/bash
# join.sh: check every picture is there, add title and end card, and make the movie with its sound
cd ~/w && venv/bin/python - <<'P' || exit 1
import bpy,sys,os,shutil; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
L=[];bad=0; os.makedirs('out/title',exist_ok=True); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def over(src,dst,draw):
    im=Image.open(src).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); draw(ImageDraw.Draw(o),*im.size); Image.alpha_composite(im,o).convert('RGB').save(dst,compress_level=1)
FT=lambda w,z:ImageFont.truetype(I%w,z)
def c_title(d,W,H,al,s):
    n=int(al); A=FT('ExtraBold',112); w=d.textlength('ONE BOMB',font=A); x=(W-w)/2; y=H-84
    d.text((x,y),'ONE BOMB'[:3 if n<2 else 8],font=A,anchor='lm',fill=(255,240,206,255),stroke_width=8,stroke_fill=(20,16,16,255))
CARD=dict(title=c_title)
Image.new('RGB',(768,432)).save('out/title/black.png')
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]
    m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    for i in range(n):
        t=i/24; D=[]
        if s['id']=='S04' and t>=1.667: D.append(('title',1. if t<2.083 else 2.))
        if D: q=f"out/title/{s['id']}_{i+1:04d}.png"; over(f[i],q,lambda d,W,H:[CARD[k](d,W,H,v,s) for k,v in D]); f[i]=q
    L+=f
B=ImageFont.truetype(I%'ExtraBold',54); R=ImageFont.truetype(I%'Medium',15)
for i in range(round(2.8*24)):
    t=i/24; e=lambda a:max(0,min(1,(t-a)/.04)); q=f'out/title/end_{i:03d}.png'
    def dr(d,W,H): d.text((W/2,H/2),'ONE BOMB',font=B,anchor='mm',fill=(255,240,206,int(255*e(.02)))); d.text((W/2,H-56),'Voices: Kokoro and ElevenLabs. Characters: MakeHuman. Surfaces: Poly Haven.',font=R,anchor='mm',fill=(170,160,150,int(255*e(.02)))); d.text((W/2,H-34),'Motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.',font=R,anchor='mm',fill=(170,160,150,int(255*e(.02))))
    over('out/title/black.png',q,dr); L.append(q)
print(len(L),'pictures',len(L)/24,'s')
if not bad:
    shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=out/one-bomb-draft.mp4; NF=$(ls out/seq | wc -l); BR=1300; echo "$NF pictures at $BR kbit/s"
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf format=yuv420p -c:v libx264 -preset slow -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 128k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
