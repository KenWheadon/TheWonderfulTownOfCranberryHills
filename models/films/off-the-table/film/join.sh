#!/bin/bash
# join.sh : check every picture is there, add the title and the end card, and make the movie with its sound.
# SRC=out/preview OUT=out/off-the-table-preview.mp4 WH=768x432 BR=1000 ANY=1 (hold the last picture where one is missing)
cd "$(dirname "$0")/.." && ${PY:-venv/bin/python} - <<'P' || exit 1
import bpy,sys,os,shutil; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
SRC=os.environ.get('SRC','out/draft'); ANY=os.environ.get('ANY'); WH=tuple(map(int,os.environ.get('WH','1280x720').split('x'))); K=WH[1]/360; L=[];bad=0; shutil.rmtree('out/title',ignore_errors=True); os.makedirs('out/title'); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; FT=lambda w,z:ImageFont.truetype(I%w,int(z*K)); RED=(196,28,34); NAVY=(24,29,52); CREAM=(255,250,240)
def spaced(d,x,y,t,f,sp,**k):
    w=sum(d.textlength(c,font=f)+sp for c in t)-sp; x-=w/2
    for c in t: d.text((x,y),c,font=f,anchor='ls',**k); x+=d.textlength(c,font=f)+sp
def title(im,al,y=.945):
    o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); W,H=im.size; spaced(d,W/2,H*y,'OFF THE TABLE',FT('ExtraBold',46),3*K,fill=(*CREAM,int(255*al)),stroke_width=int(5*K),stroke_fill=(*NAVY,int(255*al))); return Image.alpha_composite(im.convert('RGBA'),o).convert('RGB')
def caption(im,t1,t2,al,pts=None,sh=None):
    """how far away it is"""
    o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); W,H=im.size; A=int(255*al); f1,f2=FT('SemiBold',15),FT('ExtraBold',34)
    cx,cy=(W*.76,-H*.70) if pts else (W*.5,0); w=max(d.textlength(t1,font=f1)+len(t1)*1.5*K,d.textlength(t2,font=f2)+len(t2)*1.5*K)/2+16*K
    d.rounded_rectangle((cx-w,cy+H*.80,cx+w,cy+H*.975),5*K,fill=(*NAVY,int(225*al)))
    spaced(d,cx,cy+H*.855,t1,f1,1.5*K,fill=(*CREAM,A)); spaced(d,cx,cy+H*.950,t2,f2,1.5*K,fill=(255,214,64,A))
    if pts:
        from mathutils import Vector as V
        c=sh['cam']; e,l=V(c['at']),V(c['look']); z=(l-e).normalized(); x=z.cross(V((0,0,1))).normalized(); y=x.cross(z); pj=lambda p:(W/2+(V(p)-e).dot(x)/(V(p)-e).dot(z)*c['lens']/36*W,H/2-(V(p)-e).dot(y)/(V(p)-e).dot(z)*c['lens']/36*W); a,b=pj(pts[0]),pj(pts[1]); C=(255,214,64,A)
        for w,q in((6*K,(*NAVY,A)),(2.6*K,C)):
            d.line((*a,*b),fill=q,width=int(w)); [d.line((p[0],p[1]-9*K,p[0],p[1]+9*K),fill=q,width=int(w)) for p in(a,b)]
    return Image.alpha_composite(im.convert('RGBA'),o).convert('RGB')
CAP=dict(S12=(.35,9,'DISTANCE TO OFFER','1 FOOT',((-2.50,-.30,.765),(-2.21,-.30,.765))),S24=(.70,9,'DISTANCE TO HOUSE','1 FOOT, 4 INCHES',None))
def endcard():
    """the sign, on his suit"""
    W,H=WH; im=Image.new('RGB',WH,NAVY); d=ImageDraw.Draw(im)
    for i in range(-2,60): d.line((i*17*K,0,i*17*K,H),fill=(74,82,118),width=max(1,int(1.2*K)))
    x0,x1,y0,y1=W*.17,W*.83,H*.14,H*.70; d.rounded_rectangle((x0+5*K,y0+6*K,x1+5*K,y1+6*K),6*K,fill=(10,12,24)); d.rounded_rectangle((x0,y0,x1,y1),6*K,fill=(248,246,240)); d.rounded_rectangle((x0+7*K,y0+7*K,x1-7*K,y1-7*K),4*K,outline=(30,30,34),width=int(2*K))
    spaced(d,W/2,H*.29,'THIS FILM IS NOW',FT('SemiBold',21),1.5*K,fill=(30,30,34)); spaced(d,W/2,H*.475,'OFF THE TABLE',FT('ExtraBold',48),2*K,fill=RED); d.text((W/2,H*.585),'starring Business Meh, and Gold Suit Man as the negotiator',font=FT('Medium',13),anchor='mm',fill=(70,68,66))
    d.rectangle((0,H*.80,W,H),fill=NAVY)
    for j,x in enumerate(('People: MakeHuman (CC0).  Zebra and street view: Poly Haven (CC0).  Voices: Kokoro and ElevenLabs.','Motion data: mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.')): d.text((W/2,H*.875+14*K*j),x,font=FT('Medium',9.5),anchor='mm',fill=(178,184,208))
    return im
for s in SHOTS:
    n=round(s['s']*24); last=None; have=[i for i in range(1,n+1) if os.path.exists(f"{SRC}/{s['id']}/{i:04d}.png")]
    if len(have)<n: print(s['id'],'missing',n-len(have),'of',n); bad=0 if ANY else 1
    if len(have)<n and not ANY: continue
    for i in range(1,n+1):
        f=f"{SRC}/{s['id']}/{i:04d}.png"
        if not os.path.exists(f): f=last or (f"{SRC}/{s['id']}/{have[0]:04d}.png" if have else None)
        if f is None: f='out/title/black.png'; Image.new('RGB',WH,(10,10,14)).save(f)
        last=f; t=(i-1)/24
        if s['id']=='S01' and .10<=t: q=f'out/title/t_{i:04d}.png'; title(Image.open(f).resize(WH),max(0,min(1,(t-.10)/.12,(s['s']-.10-t)/.15))).save(q,compress_level=1); f=q
        if s['id'] in CAP and t>=CAP[s['id']][0]: c=CAP[s['id']]; q=f"out/title/c_{s['id']}_{i:04d}.png"; caption(Image.open(f).convert('RGB').resize(WH),c[2],c[3],min(1,(t-c[0])/.10),c[4],s).save(q,compress_level=1); f=q
        L.append(f)
endcard().save('out/title/end.png'); L+=['out/title/end.png']*round(3.2*24); print(len(L),'pictures',len(L)/24,'s')
if not bad: shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
[ -n "$CARDS" ] && exit
O=${OUT:-out/off-the-table.mp4}; NF=$(ls out/seq | wc -l); BR=${BR:-1650}; W=${WH:-1280x720}
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf scale=${W/x/:}:flags=lanczos,format=yuv420p -c:v libx264 -preset ${PRE:-slow} -profile:v high -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 160k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
