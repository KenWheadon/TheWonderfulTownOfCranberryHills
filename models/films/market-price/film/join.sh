#!/bin/bash
# join.sh: check every picture is there, add the flash and the credits, and make the movie with its sound, under 20 MB
cd ~/w && .venv/bin/python - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
L=[];bad=0; os.makedirs('out/title',exist_ok=True); os.makedirs('out/seq',exist_ok=True); [os.remove('out/seq/'+x) for x in os.listdir('out/seq')]; I='/usr/share/fonts/opentype/inter/Inter-%s.otf'; F=ImageFont.truetype(I%'Medium',12)
def white(im,k): return Image.blend(im,Image.new('RGB',im.size,(255,246,226)),k)
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    for i in range(n):
        t=i/24; q=f"out/title/{s['id']}_{i+1:04d}.png"
        if s['id']=='S41':
            im=Image.open(f[i]).convert('RGB'); a=max(0,min(1,(t-1.2)/.5)); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); d.rectangle((0,404,768,432),fill=(20,8,6,int(190*a))); d.text((384,418),'Motion capture data from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217.',font=F,anchor='mm',fill=(245,238,225,int(255*a))); im=Image.alpha_composite(im.convert('RGBA'),o).convert('RGB'); e=max(0,(t-4.6)/.35); im=Image.blend(im,Image.new('RGB',im.size),min(1,e)); im.save(q,compress_level=1); f[i]=q
        if s['id'] in('S24','S26'): LU=[min(255,int(255*1.08*(v/255)**.78+.5)) for v in range(256)]; Image.open(f[i]).convert('RGB').point(LU*3).save(q,compress_level=1); f[i]=q      # night, a little lighter
        if s['id']=='S38': Image.open(f[i]).convert('RGB').crop((13,0,755,417)).resize((768,432),Image.LANCZOS).point([min(255,int(255*1.08*(v/255)**.78+.5)) for v in range(256)]*3).save(q,compress_level=1); f[i]=q      # keeps the rim of a third plate out of the picture
        if s['id']=='S01' and t<.6: Image.blend(Image.new('RGB',(768,432)),Image.open(f[i]).convert('RGB'),t/.6).save(q,compress_level=1); f[i]=q
    L+=f
if not bad: [os.symlink(os.path.abspath(x),f'out/seq/{i:05d}.png') for i,x in enumerate(L)]
print(len(L),'pictures',len(L)/24,'s'); sys.exit(bad)
P
N=$(ls out/seq | wc -l); BR=$(python3 -c "print(int(18.4*8e6/($N/24)/1000-133))"); O=out/market-price.mp4; echo "$N pictures at $BR kbit/s"
X="-frames:v $N -vf format=yuv420p -c:v libx264 -preset slow -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k -passlogfile out/pass"
ffmpeg -v error -y -framerate 24 -i out/seq/%05d.png $X -pass 1 -an -f null /dev/null && ffmpeg -v error -y -framerate 24 -i out/seq/%05d.png -i out/mix.wav $X -pass 2 -af alimiter=limit=0.66:level=disabled:attack=2 -c:a aac -b:a 128k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
