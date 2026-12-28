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
def c_title(d,W,H,al,s): d.text((W-28,H-78),'BUSINESS MEH',font=FT('ExtraBold',62),anchor='rm',fill=(255,214,120,int(255*al)),stroke_width=5,stroke_fill=(22,24,44,int(240*al)))
def dist(d,W,H,al,s,n,x0,x1,y,ty):
    """a surveyor's line between his mouth and the food"""
    c=(255,232,60,int(255*al)); k=(12,12,12,int(210*al)); x1=x0+(x1-x0)*min(1,al)
    for w,q in((9,k),(4,c)): d.line((x0,y,x1,y),fill=q,width=w); [d.line((x,y-16,x,y+16),fill=q,width=w) for x in(x0,x1)]; [d.line((x,y,x+e*13,y+f*9),fill=q,width=w) for x,e in((x0,1),(x1,-1)) for f in(-1,1)]
    d.text((W/2,ty),'DISTANCE TO FOOD:  '+n,font=FT('ExtraBold',40),anchor='mm',fill=c,stroke_width=5,stroke_fill=k)
CARD=dict(title=c_title,d1=lambda d,W,H,al,s:dist(d,W,H,al,s,'1 FOOT',*D1),d2=lambda d,W,H,al,s:dist(d,W,H,al,s,'2 FEET',*D2),d3=lambda d,W,H,al,s:dist(d,W,H,al,s,'3 FEET',*D3))
D1=(385,470,218,50); D2=(275,455,300,48); D3=(145,262,182,44)
WHEN=[('S01',1.9,4.2,'title'),('S03',.35,2.0,'d1'),('S07',3.2,5.0,'d2'),('S12',2.45,3.7,'d3')]
Image.new('RGB',(768,432)).save('out/title/black.png')
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]
    m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    for i in range(n):
        t=i/24; D=[]
        [D.append((k,min(1,(t-a0)/.12+.05,(a1-t)/.10+.05) if a1<s['s'] else min(1,(t-a0)/.12+.05))) for sid,a0,a1,k in WHEN if sid==s['id'] and a0<=t<a1]
        if D: q=f"out/title/{s['id']}_{i+1:04d}.png"; over(f[i],q,lambda d,W,H:[CARD[k](d,W,H,v,s) for k,v in D]); f[i]=q
    L+=f
B=ImageFont.truetype(I%'ExtraBold',36); R=ImageFont.truetype(I%'Medium',12)
for i in range(round(2.8*24)):
    t=i/24; e=lambda a:max(0,min(1,(t-a)/.04)); q=f'out/title/end_{i:03d}.png'
    def dr(d,W,H): d.text((W/2,H/2),'BUSINESS MEH',font=FT('ExtraBold',54),anchor='mm',fill=(255,240,206,int(255*e(.35)))); [d.text((W/2,H-y),x,font=R,anchor='mm',fill=(170,160,150,int(255*e(.35)))) for y,x in((40,'Motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.'),)]
    over('out/title/black.png',q,dr); L.append(q)
print(len(L),'pictures',len(L)/24,'s')
if not bad:
    shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=out/business-meh-draft.mp4; NF=$(ls out/seq | wc -l); BR=${BR:-1560}; echo "$NF pictures at $BR kbit/s"
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf format=yuv420p -c:v libx264 -preset slow -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 128k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
