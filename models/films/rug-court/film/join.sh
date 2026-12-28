#!/bin/bash
# join.sh: check every picture is there, add the title, and make the movie with its sound
cd ~/w && venv/bin/python - <<'P' || exit 1
import bpy,sys,os; sys.path.insert(0,'film')
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
L=[];bad=0; os.makedirs('out/title',exist_ok=True); I='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def over(src,dst,draw):
    im=Image.open(src).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); draw(ImageDraw.Draw(o),*im.size); Image.alpha_composite(im,o).convert('RGB').save(dst,compress_level=1)
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S01':
        for i in range(n):
            t=i/24
            if 2.3<=t<4.5: al=min(1,(t-2.3)/.2,(4.5-t)/.2); q=f"out/title/S01_{i+1:04d}.png"; F=ImageFont.truetype(I%'ExtraBold',64); over(f[i],q,lambda d,W,H:d.text((W/2,H-66),'RUG COURT',font=F,anchor='mm',fill=(255,226,150,int(255*al)),stroke_width=5,stroke_fill=(70,12,14,int(240*al)))); f[i]=q
    L+=f
print(len(L),'pictures',len(L)/24,'s'); open('out/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\nduration {1/24:.8f}\n" for x in L)); sys.exit(bad)
P
O=out/rug-court-draft.mp4; ID=$(awk '/duration/{s+=$2} END{print s}' out/list.txt); BR=$(python3 -c "print(int(18.6*8e6/$ID/1000-165))"); echo "$ID s at $BR kbit/s"
rm -rf out/seq; mkdir out/seq; awk -F"'" '/^file/{printf "%s out/seq/%05d.png\n",$2,++n}' out/list.txt | while read a b; do ln -s "$a" "$b"; done
V="-framerate 24 -i out/seq/%05d.png"; X="-vf format=yuv420p -c:v libx264 -preset slow -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*4))k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile out/pass -an -f null /dev/null && ffmpeg -v error -y $V -i out/mix.wav $X -pass 2 -passlogfile out/pass -c:a aac -b:a 160k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
