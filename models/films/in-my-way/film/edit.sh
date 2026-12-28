#!/bin/bash
# frames + end title + mix -> movie. usage: edit.sh out.mp4 [crf]
cd ~/w; N=$(v/bin/python -c "import json;e=json.load(open('edit.json'))[-1];print(e[1]+e[2])"); [ "$(ls fr/*.jpg | wc -l)" = "$N" ] || { echo "missing frames: $(ls fr/*.jpg | wc -l) of $N"; exit 1; }
v/bin/python - <<'P'
from PIL import Image,ImageDraw,ImageFont
import glob
f=lambda b,s:ImageFont.truetype([p for p in glob.glob('/usr/share/fonts/truetype/**/DejaVuSans%s.ttf'%('-Bold' if b else ''),recursive=True)][0],s)
im=Image.new('RGB',(1280,720),(14,15,17));d=ImageDraw.Draw(im);d.text((640,330),'IN MY WAY',font=f(1,92),fill=(236,230,216),anchor='mm');d.text((640,425),'starring Mr. Finley',font=f(0,30),fill=(222,96,44),anchor='mm');im.save('title.png');Image.new('RGB',(1280,720),(0,0,0)).save('black.png')
P
ffmpeg -y -v error -framerate 24 -i fr/%05d.jpg -loop 1 -framerate 24 -t 0.75 -i black.png -loop 1 -framerate 24 -t 2.45 -i title.png -i mix.wav -filter_complex "[0:v]format=yuv420p[a];[1:v]format=yuv420p[k];[2:v]fade=out:47:11,format=yuv420p[b];[a][k][b]concat=n=3:v=1[v]" -map "[v]" -map 3:a -c:v libx264 -preset medium -crf ${2:-17} -pix_fmt yuv420p -color_range tv -c:a aac -b:a 224k -movflags +faststart -shortest "$1" && ls -la "$1"
