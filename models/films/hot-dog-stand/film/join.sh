#!/bin/bash
# join.sh: put the words on the finished pictures (out/hd/draft) and make the movie with out/mix.wav
cd ~/w && python - <<'P'
import bpy,sys,os,subprocess; sys.path.insert(0,'film')
from shots import SHOTS
from supers import draw
from PIL import Image
os.makedirs('out/seq',exist_ok=True); k=0
CREDIT=(0,9,'Motion data from mocap.cs.cmu.edu. The database was|created with funding from NSF EIA-0196217.','credit')
for s in SHOTS:
    sup=list(s.get('sup') or [])+([CREDIT] if s['id']=='S09' else [])
    for i in range(round(s['s']*24)):
        draw(Image.open(f"out/hd/draft/{s['id']}/{i+1:04d}.png").convert('RGB'),sup,i/24).save(f'out/seq/{k:05d}.png',compress_level=1); k+=1
def enc(name,*a): subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i','out/seq/%05d.png','-i','out/mix.wav','-frames:v',str(k),'-vf','format=yuv420p','-c:v','libx264','-preset','slow',*a,'-movflags','+faststart',name],check=True)
enc('out/hot-dog-stand-commercial.mp4','-crf','18','-c:a','aac','-b:a','224k')
print(k,k/24)
P
