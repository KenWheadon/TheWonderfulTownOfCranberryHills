#!/bin/bash
# join.sh: check every picture is there, add the title, his subtitles and the end card, and make the movie with its sound. SRC=out/draft
cd "$(dirname "$0")/.." && ${PY:-venv/bin/python} - <<'P' || exit 1
import bpy,sys,os,shutil; sys.path.insert(0,'film')
from shots import FILM as SHOTS,IN,OUT
from PIL import Image,ImageDraw,ImageFont
SRC=os.environ.get('SRC','out/draft'); ANY=os.environ.get('ANY'); L=[];bad=0; os.makedirs('out/title',exist_ok=True); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; FT=lambda w,z:ImageFont.truetype(I%w,z); WH=(960,540)
def over(src,dst,draw):
    im=Image.open(src).convert('RGBA').resize(WH); o=Image.new('RGBA',im.size,(0,0,0,0)); draw(ImageDraw.Draw(o),*im.size); Image.alpha_composite(im,o).convert('RGB').save(dst,compress_level=1)
def spaced(d,x,y,t,f,sp,**k):
    w=sum(d.textlength(c,font=f)+sp for c in t)-sp; x-=w/2
    for c in t: d.text((x,y),c,font=f,anchor='ls',**k); x+=d.textlength(c,font=f)+sp
def title(d,y,al,z=62): spaced(d,480,y,'HOW DO I LOOK?',FT('ExtraBold',z),3,fill=(255,232,186,int(255*al)),stroke_width=6,stroke_fill=(74,4,30,int(245*al)))
Image.new('RGB',WH,(12,8,12)).save('out/title/black.png')
for s in SHOTS:
    n0,n1=round(IN[s['id']]*24),round(OUT[s['id']]*24); n=n1-n0; f=[f"{SRC}/{s['id']}/{i:04d}.png" for i in range(n0+1,n1+1)]; m=[x for x in f if not os.path.exists(x)]
    if m and ANY:                                              # a rough cut: hold the last picture there is
        last=None; have=[x for x in f if os.path.exists(x)]; g=[]
        for x in f: last=x if os.path.exists(x) else last or (have[0] if have else 'out/title/black.png'); g.append(last)
        f=g
    elif m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    for i in range(n):
        t=(i+n0)/24; q=f"out/title/{s['id']}_{i+1:04d}.png"; hit=[x for x in s.get('sub',[]) if x[1]<=t<x[2]]
        if hit: x,a,b=hit[0]; al=min(1,(t-a)/.12+.05,(b-t)/.12+.01); F=FT('SemiBold',36); over(f[i],q,lambda d,W,H:d.text((W/2,H-44),f'[{x}]',font=F,anchor='mm',fill=(255,255,255,int(255*al)),stroke_width=5,stroke_fill=(10,8,10,int(240*al)))); f[i]=q
        if s.get('title') and s['title'][0]<=t<s['title'][1]: over(f[i],q,lambda d,W,H:title(d,H-46,min(1,(t-s['title'][0])/.10+.3))); f[i]=q
    L+=f
CR=['Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.','People: MakeHuman (CC0).  Animals: maxliebscher, animaJS (MIT).']
for i in range(round(3.6*24)):
    t=i/24; q=f'out/title/end_{i:03d}.png'
    def dr(d,W,H): title(d,H/2-20,min(1,t/.1+.3),62); d.text((W/2,H/2+34),'starring  THE CYCLOPS,  EYE WITNESS  and  MADAME HEM',font=FT('SemiBold',21),anchor='mm',fill=(255,232,186,int(255*min(1,max(0,t-.5)/.2)))); d.text((W/2,H/2+66),'also walking out: THE SNAIL',font=FT('Medium',17),anchor='mm',fill=(214,190,176,int(255*min(1,max(0,t-1.5)/.2)))); [d.text((W/2,H-50+19*j),x,font=FT('Medium',13),anchor='mm',fill=(176,160,148,255)) for j,x in enumerate(CR)]
    over('out/title/black.png',q,dr); L.append(q)
print(len(L),'pictures',len(L)/24,'s')
if not bad: shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=${OUT:-out/how-do-i-look.mp4}; NF=$(ls out/seq | wc -l); BR=${BR:-1650}; echo "$NF pictures at $BR kbit/s"
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf format=yuv420p -c:v libx264 -preset ${PRE:-slow} -profile:v high -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 160k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
