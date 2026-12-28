#!/bin/bash
# join.sh: check frame counts, add the title to S01, and make the movie in two passes so it stays under 20 MB
cd "${FILM_WORK:-~/w}"; ~/w/.venv/bin/python - <<'P' || exit 1
import sys,os; sys.path.insert(0,os.path.expanduser('~/w/rugn'))
from shots import SHOTS
from PIL import Image,ImageDraw,ImageFont
fp='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; bad=0; L=[]; os.makedirs('out/title',exist_ok=True)
for s in SHOTS:
    n=round(s['s']*24); f=[f"out/draft/{s['id']}/{i:04d}.png" for i in range(1,n+1)]; m=[x for x in f if not os.path.exists(x)]
    if m: print(s['id'],'missing',len(m),'of',n); bad=1; continue
    if s['id']=='S01':
        for i in range(24,n):
            a=min(1,(i-24)/10,(n-i)/10); im=Image.open(f[i]).convert('RGBA'); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o)
            d.text((384,300),'RUGNAROK',font=ImageFont.truetype(fp,84),anchor='ma',fill=(255,214,74,int(255*a)),stroke_width=4,stroke_fill=(60,12,10,int(230*a)))
            q=f"out/title/{i+1:04d}.png"; Image.alpha_composite(im,o).convert('RGB').save(q,compress_level=1); f[i]=q
    L+=f
print(len(L),'frames',len(L)/24,'s'); open('out/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\nduration {1/24:.8f}\n" for x in L)); sys.exit(bad)
P
rm -rf out/seq; mkdir out/seq; i=0; grep ^file out/list.txt | cut -d"'" -f2 | while read f; do i=$((i+1)); ln -s "$f" "$(printf out/seq/%05d.png $i)"; done   # a plain numbered sequence, so both passes see the same frames
rm -f out/p2*; KB=${KBPS:-1660}; V="-map 0:v -vf format=yuv420p -c:v libx264 -preset slow -b:v ${KB}k -maxrate 4M -bufsize 8M -passlogfile out/p2"; C="-v error -y -framerate 24 -i out/seq/%05d.png -i out/mix.wav"
ffmpeg $C $V -pass 1 -an -f null - && ffmpeg $C $V -pass 2 -map 1:a -c:a aac -b:a 160k -movflags +faststart out/draft.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 out/draft.mp4; ls -l out/draft.mp4
