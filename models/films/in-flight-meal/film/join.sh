#!/bin/bash
# join.sh : check every picture is there, add the title and the end card, and make the movie with its sound.
# SRC=out/preview OUT=out/in-flight-meal-preview.mp4 WH=640x360 BR=600 ANY=1 (hold the last picture where one is missing)
cd "$(dirname "$0")/.." && ${PY:-venv/bin/python} - <<'P' || exit 1
import sys,os,shutil; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
SRC=os.environ.get('SRC','out/draft'); ANY=os.environ.get('ANY'); WH=tuple(map(int,os.environ.get('WH','1280x720').split('x'))); K=WH[1]/360; L=[];bad=0; shutil.rmtree('out/title',ignore_errors=True); os.makedirs('out/title'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; FT=lambda w,z:ImageFont.truetype(I%w,int(z*K)); RED=(150,14,38)
def spaced(d,x,y,t,f,sp,**k):
    w=sum(d.textlength(c,font=f)+sp for c in t)-sp; x-=w/2
    for c in t: d.text((x,y),c,font=f,anchor='ls',**k); x+=d.textlength(c,font=f)+sp
def title(im,al,y=.90):
    o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); W,H=im.size; spaced(d,W/2,H*y,'IN-FLIGHT MEAL',FT('ExtraBold',50),3*K,fill=(255,250,240,int(255*al)),stroke_width=int(5*K),stroke_fill=(*RED,int(255*al))); return Image.alpha_composite(im.convert('RGBA'),o).convert('RGB')
def endcard():
    """the safety card in the seat pocket"""
    W,H=WH; im=Image.new('RGB',WH,(20,30,62)); d=ImageDraw.Draw(im); m=14*K; d.rounded_rectangle((m,m,W-m,H-m),16*K,outline=(255,250,240),width=int(2*K)); d.rectangle((m+K,H*.60,W-m-K,H*.60+8*K),fill=RED); d.rectangle((m+K,H*.60+10*K,W-m-K,H*.60+13*K),fill=(240,165,40))
    spaced(d,W/2,H*.40,'IN-FLIGHT MEAL',FT('ExtraBold',52),3*K,fill=(255,250,240)); d.text((W/2,H*.51),'starring Sushi Man, who cannot fly',font=FT('Medium',19),anchor='mm',fill=(240,214,170))
    d.text((W/2,H*.72),'CRANBERRY AIR  ·  Please keep this card in the seat pocket. If there is a seat.',font=FT('SemiBold',11.5),anchor='mm',fill=(255,250,240))
    for j,x in enumerate(('People: MakeHuman (CC0).  Ducks and gull: maxliebscher, animaJS (MIT).  Voices: Kokoro.','Everything else was made in code, in Blender.')): d.text((W/2,H*.82+14*K*j),x,font=FT('Medium',9),anchor='mm',fill=(170,178,205))
    return im
for s in SHOTS:
    n=round(s['s']*24); last=None; have=[i for i in range(1,n+1) if os.path.exists(f"{SRC}/{s['id']}/{i:04d}.png")]
    if len(have)<n and not ANY: print(s['id'],'missing',n-len(have),'of',n); bad=1; continue
    for i in range(1,n+1):
        f=f"{SRC}/{s['id']}/{i:04d}.png"
        if not os.path.exists(f): f=last or (f"{SRC}/{s['id']}/{have[0]:04d}.png" if have else None)
        if f is None: f='out/title/black.png'; Image.new('RGB',WH,(10,10,14)).save(f)
        last=f; t=(i-1)/24
        if s['id'] in('S01A','S02') and (.6<=t or s['id']=='S02') and not(s['id']=='S02' and t>.9): t_=t+(2.7 if s['id']=='S02' else 0); q=f"out/title/{s['id']}_{i:04d}.png"; title(Image.open(f).resize(WH),min(1,(t_-.6)/.15,max(0,(3.6-t_)/.15))).save(q,compress_level=1); f=q
        L.append(f)
endcard().save('out/title/end.png'); L+=['out/title/end.png']*round(3.0*24); print(len(L),'pictures',len(L)/24,'s')
if not bad: shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=${OUT:-out/in-flight-meal.mp4}; NF=$(ls out/seq | wc -l); BR=${BR:-1650}; W=${WH:-1280x720}
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf scale=${W/x/:}:flags=lanczos,format=yuv420p -c:v libx264 -preset ${PRE:-slow} -profile:v high -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 160k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
