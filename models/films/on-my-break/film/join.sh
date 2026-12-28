#!/bin/bash
# join.sh: check every picture is there, add title and end card, and make the movie with its sound
cd ~/w && venv/bin/python - <<'P' || exit 1
import bpy,sys,os,shutil; sys.path.insert(0,'film')
from shots import SHOTS,END_AT
SHOTS=SHOTS[:[s['id'] for s in SHOTS].index(END_AT)+1]
from PIL import Image,ImageDraw,ImageFont
L=[];bad=0; os.makedirs('out/title',exist_ok=True); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def over(src,dst,draw):
    im=Image.open(src).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); draw(ImageDraw.Draw(o),*im.size); Image.alpha_composite(im,o).convert('RGB').save(dst,compress_level=1)
FT=lambda w,z:ImageFont.truetype(I%w,z)
def c_title(d,W,H,al,s): d.text((W/2,H-52),'ON MY BREAK',font=FT('ExtraBold',62),anchor='mm',fill=(255,240,214,int(255*al)),stroke_width=4,stroke_fill=(20,14,16,int(230*al)))
def c_time(d,W,H,al,s):
    A=int(255*al); w=max(FT('ExtraBold',34).getlength(s['time']),FT('Bold',17).getlength(s.get('place','')))+32; h=84 if 'place' in s else 58; d.rectangle((22,20,22+w,20+h),fill=(18,16,16,int(205*al))); d.rectangle((22,20,27,20+h),fill=(236,232,222,A)); d.text((40,27),s['time'],font=FT('ExtraBold',34),fill=(255,240,214,A))
    if 'place' in s: d.text((40,72),s['place'],font=FT('Bold',17),fill=(214,196,160,A))
def c_card(d,W,H,t,s):
    k,v,_=s['card']; al=min(1,t/.12); w=max(FT('Bold',17).getlength(k),FT('ExtraBold',40).getlength(v))+36; h=88; x=W-w-22; y=20; d.rectangle((x,y,x+w,y+h),fill=(18,16,16,int(205*al))); d.rectangle((x,y,x+5,y+h),fill=(236,190,60,int(255*al))); d.text((x+20,y+11),k,font=FT('Bold',17),fill=(214,196,160,int(255*al)))
    if t>=.55: d.text((x+20,y+58),v,font=FT('ExtraBold',40),fill=(255,214,70,255),anchor='lm')
CARD=dict(title=c_title,time=c_time,card=c_card)
Image.new('RGB',(768,432)).save('out/title/black.png')
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]
    m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    for i in range(n):
        t=i/24; D=[]
        if s['id']=='S01' and 1.7<=t<4.7: D.append(('title',min(1,(t-1.7)/.35,(4.7-t)/.3)))
        if 'time' in s and .1<=t<2.3: D.append(('time',min(1,(t-.1)/.15,(2.3-t)/.25)))
        if 'card' in s and t>=s['card'][2]: D.append(('card',t-s['card'][2]))
        if D: q=f"out/title/{s['id']}_{i+1:04d}.png"; over(f[i],q,lambda d,W,H:[CARD[k](d,W,H,v,s) for k,v in D]); f[i]=q
    L+=f
B=ImageFont.truetype(I%'ExtraBold',54); R=ImageFont.truetype(I%'Medium',15)
for i in range(round(3.6*24)):
    t=i/24; al=max(0,min(1,(t-.35)/.15)); q=f'out/title/end_{i:03d}.png'; over('out/title/black.png',q,lambda d,W,H:(d.text((W/2,H/2-14),'ON MY BREAK',font=B,anchor='mm',fill=(255,240,214,int(255*al))),d.text((W/2,H-34),'Motion data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.',font=R,anchor='mm',fill=(170,160,150,int(255*al))))); L.append(q)
print(len(L),'pictures',len(L)/24,'s')
if not bad:
    shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=out/on-my-break-draft-2.mp4; NF=$(ls out/seq | wc -l); BR=$(python3 -c "print(int(18.6*8e6/($NF/24)/1000-133))"); echo "$NF pictures at $BR kbit/s"
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf format=yuv420p -c:v libx264 -preset slow -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 128k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
