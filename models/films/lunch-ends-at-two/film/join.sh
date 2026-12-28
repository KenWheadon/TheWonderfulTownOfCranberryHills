#!/bin/bash
# join.sh: check every picture is there, add title and end card, and make the movie with its sound
cd ~/w && venv/bin/python - <<'P' || exit 1
import bpy,sys,os,shutil; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
L=[];bad=0; os.makedirs('out/title',exist_ok=True); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; SER=os.environ.get('TITLEFONT','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')
FT=lambda w,z:ImageFont.truetype(I%w,z)
def over(src,dst,draw):
    im=Image.open(src).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); draw(ImageDraw.Draw(o),*im.size); Image.alpha_composite(im,o).convert('RGB').save(dst,compress_level=1)
def spaced(d,x,y,t,f,sp,**k):
    w=sum(d.textlength(c,font=f)+sp for c in t)-sp; x-=w/2
    for c in t: d.text((x,y),c,font=f,anchor='ls',**k); x+=d.textlength(c,font=f)+sp
def title(d,W,H,al):
    f=ImageFont.truetype(SER,44); c=(255,226,160,int(255*al)); k=(30,12,6,int(245*al)); spaced(d,W/2,H-46,'LUNCH ENDS AT TWO',f,5,fill=c,stroke_width=5,stroke_fill=k)
Image.new('RGB',(768,432)).save('out/title/black.png')
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S03':
        for i in range(n):
            t=i/24
            if t>=1.55: q=f"out/title/S03_{i+1:04d}.png"; over(f[i],q,lambda d,W,H:title(d,W,H,1.)); f[i]=q
    L+=f
R=ImageFont.truetype(I%'Medium',12); CR=['Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.']+os.environ.get('CREDIT','').split('|')
for i in range(round(4.0*24)):
    t=i/24; al=1. if t>=.15 else 0.; q=f'out/title/end_{i:03d}.png'
    def dr(d,W,H): spaced(d,W/2,H/2+14,'LUNCH ENDS AT TWO',ImageFont.truetype(SER,40),5,fill=(255,226,160,int(255*al))); [d.text((W/2,H-44+16*j),x,font=R,anchor='mm',fill=(170,160,150,int(255*al))) for j,x in enumerate(CR) if x]
    over('out/title/black.png',q,dr); L.append(q)
print(len(L),'pictures',len(L)/24,'s')
if not bad: shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=out/lunch-ends-at-two.mp4; NF=$(ls out/seq | wc -l); BR=${BR:-1150}; echo "$NF pictures at $BR kbit/s"
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf format=yuv420p -c:v libx264 -preset slow -profile:v high -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 128k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
