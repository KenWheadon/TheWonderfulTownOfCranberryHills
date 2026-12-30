#!/bin/bash
# join.sh: check every picture is there, add the small words to the title card, and make the movie with its sound. SRC=out/draft
cd "$(dirname "$0")/.." && ${PY:-python} - <<'P' || exit 1
import bpy,sys,os,shutil; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
SRC=os.environ.get('SRC','out/draft'); ANY=os.environ.get('ANY'); L=[];bad=0; os.makedirs('out/title',exist_ok=True); FT=lambda w,z:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%w,z)
CR=['Motion data from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.','People: MakeHuman (CC0).  Animals: maxliebscher, animaJS (MIT).  Textures: Poly Haven (CC0).']; INK,HALO=(34,26,20),(250,246,238)
for s in SHOTS:
    n=round(s['s']*24); f=[f"{SRC}/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m and ANY:                                              # a rough cut: hold the last picture there is
        last=None; have=[x for x in f if os.path.exists(x)]; b=f"out/board/{s['id']}"; have=have or [b+'/'+sorted(os.listdir(b))[0]]; g=[]
        for x in f: last=x if os.path.exists(x) else last or have[0]; g.append(last)
        f=g
    elif m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S41':
        for i in range(n):
            t=i/24; q=f"out/title/{s['id']}_{i+1:04d}.png"; im=Image.open(f[i]).convert('RGBA').resize((960,540)); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); a=lambda t0:int(255*min(1,max(0,t-t0)/.2)); k=dict(anchor='mm',stroke_width=4)
            d.text((480,96),'THE WONDERFUL TOWN OF CRANBERRY HILLS',font=FT('Bold',24),fill=(*INK,a(.5)),stroke_fill=(*HALO,a(.5)),**k)
            d.text((480,136),'starring  THE ZEBRA  and  THE UNICORN',font=FT('SemiBold',22),fill=(*INK,a(.8)),stroke_fill=(*HALO,a(.8)),**k)
            d.text((480,166),'with  BARB,  THE BEAN CAN WOMAN  and  THE MIME',font=FT('SemiBold',17),fill=(*INK,a(1.1)),stroke_fill=(*HALO,a(1.1)),**k)
            for j,x in enumerate(CR): d.text((480,494+19*j),x,font=FT('Medium',13),fill=(*INK,a(.5)),stroke_fill=(*HALO,a(.5)),anchor='mm',stroke_width=3)
            Image.alpha_composite(im,o).convert('RGB').save(q,compress_level=1); f[i]=q
    L+=f
print(len(L),'pictures',len(L)/24,'s')
if not bad: shutil.rmtree('out/seq',ignore_errors=True); os.makedirs('out/seq'); [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
sys.exit(bad)
P
O=${OUT:-out/not-beans.mp4}; NF=$(ls out/seq | wc -l); BR=${BR:-2600}; echo "$NF pictures at $BR kbit/s"
V="-framerate 24 -i out/seq/%05d.png"; X="-frames:v $NF -vf format=yuv420p -c:v libx264 -preset ${PRE:-slow} -profile:v high -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -af alimiter=limit=.70:level=0 -c:a aac -b:a 192k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
