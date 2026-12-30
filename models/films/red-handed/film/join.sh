#!/bin/bash
# join.sh : check every picture is there, add the black with the crunch in it and the title card, and make the movie with its sound.
# SRC=out/draft OUT=out/red-handed-preview.mp4 WH=960x540 BR=900 ANY=1 (hold the last picture where one is missing)
cd "$(dirname "$0")/.." && ${PY:-python} - <<'P' || exit 1
import bpy,sys,os,shutil; sys.path.insert(0,'film')
from shots import SHOTS,BLACK,CARD
import rh as RH
from PIL import Image,ImageDraw,ImageFont
SRC=os.environ.get('SRC','out/draft'); ANY=os.environ.get('ANY'); WH=tuple(map(int,os.environ.get('WH','960x540').split('x'))); K=WH[1]/540; L=[];bad=0; shutil.rmtree('out/title',ignore_errors=True); os.makedirs('out/title'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; FT=lambda w,z:ImageFont.truetype(I%w,int(z*K))
OR,RD,INK,PAPER=(240,118,30),(214,24,28),(34,26,34),(246,238,220)
def hand(col,size,turn):
    q=Image.new('L',(600,600),0); RH.hand(ImageDraw.Draw(q),282,300,516,255,1.3); q=q.rotate(turn,Image.BICUBIC).resize((int(size*K),)*2,Image.LANCZOS); o=Image.new('RGBA',q.size,(*col,255)); o.putalpha(q); return o
HANDS_=[(OR,150,14,70,60),(OR,130,-22,250,20),(OR,160,30,690,8),(OR,140,-12,835,120),(OR,150,8,20,330),(OR,130,-30,820,360),(OR,115,20,655,352),(OR,120,-8,215,350)]
def card(n):
    """the colour chart, used: orange hands arrive one by one, and then a red one"""
    W,H=WH; im=Image.new('RGBA',WH,(*PAPER,255)); d=ImageDraw.Draw(im); m=12*K; d.rounded_rectangle((m,m,W-m,H-m),14*K,outline=INK,width=int(3*K))
    for c,z,t,x,y in HANDS_[:n]: h=hand(c,z,t); im.alpha_composite(h,(int(x*K),int(y*K)))
    d=ImageDraw.Draw(im); d.text((W/2,H*.40),'RED-HANDED',font=FT('ExtraBold',112),anchor='mm',fill=INK,stroke_width=int(9*K),stroke_fill=PAPER); d.text((W/2,H*.555),'starring the CHEETO CLOWN',font=FT('Bold',34),anchor='mm',fill=RD,stroke_width=int(6*K),stroke_fill=PAPER); d.text((W/2,H*.632),"with Granny, the Zebra, Tony's cook and the Cranberry Hills police",font=FT('SemiBold',20),anchor='mm',fill=INK,stroke_width=int(5*K),stroke_fill=PAPER)
    for j,x in enumerate(('Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.','People: MakeHuman (CC0).  Voices: Kokoro.  Everything else was made in code, in Blender.')): d.text((W/2,H*.915+15*K*j),x,font=FT('Medium',12),anchor='mm',fill=(96,82,84),stroke_width=int(4*K),stroke_fill=PAPER)
    if n>len(HANDS_): h=hand(RD,132,0); im.alpha_composite(h,(int(420*K),int(354*K)))
    return im.convert('RGB')
Image.new('RGB',WH,(0,0,0)).save('out/title/black.png');
for s in SHOTS:
    n=round(s['s']*24); last=None; have=[i for i in range(1,n+1) if os.path.exists(f"{SRC}/{s['id']}/{i:04d}.png")]
    if len(have)<n and not ANY: print(s['id'],'missing',n-len(have),'of',n); bad=1; continue
    for i in range(1,n+1):
        f=f"{SRC}/{s['id']}/{i:04d}.png"
        if not os.path.exists(f): f=last or (f"{SRC}/{s['id']}/{have[0]:04d}.png" if have else 'out/title/black.png')
        last=f; L.append(f)
L+=['out/title/black.png']*round(BLACK*24)
for n in range(len(HANDS_)+2): card(n).save(f'out/title/card{n}.png')
B=60/116; AT=[.05+.10*j for j in range(8)]+[.10+3*B]
for i in range(round(CARD*24)): t=i/24; L.append(f'out/title/card{sum(t>=a-.02 for a in AT)}.png')
print(len(L),'pictures',len(L)/24,'s')
if not bad: shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=${OUT:-out/red-handed-preview.mp4}; NF=$(ls out/seq | wc -l); BR=${BR:-900}; W=${WH:-960x540}
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf scale=${W/x/:}:flags=lanczos,format=yuv420p -c:v libx264 -preset ${PRE:-slow} -profile:v high -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 160k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
