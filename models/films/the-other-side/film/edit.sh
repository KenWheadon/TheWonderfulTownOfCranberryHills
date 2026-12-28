#!/bin/bash
# frames + end title + mix -> movie. usage: edit.sh out.mp4 [crf]
cd ~/w; N=$(v/bin/python -c "import json;e=json.load(open('edit.json'))['ed'][-1];print(e[1]+e[2])"); [ "$(ls fr/*.jpg | wc -l)" = "$N" ] || { echo "missing frames: $(ls fr/*.jpg | wc -l) of $N"; exit 1; }
v/bin/python - <<'P'
from kit import font
from PIL import Image,ImageDraw
im=Image.new('RGB',(1280,720),(14,15,17));d=ImageDraw.Draw(im);d.text((640,335),'THE OTHER SIDE',font=font(76),fill=(236,230,216),anchor='mm');d.text((640,415),'starring Mr. Finley',font=font(30,False),fill=(222,96,44),anchor='mm');im.save('title.png')
P
ffmpeg -y -v error -framerate 24 -i fr/%05d.jpg -loop 1 -framerate 24 -t 2.4 -i title.png -i mix.wav -filter_complex "[0:v]format=yuv420p[a];[1:v]fade=in:0:8,fade=out:46:11,format=yuv420p[b];[a][b]concat=n=2:v=1[v]" -map "[v]" -map 2:a -c:v libx264 -preset slow -crf ${2:-17} -pix_fmt yuv420p -color_range tv -c:a aac -b:a 224k -movflags +faststart -shortest "$1" && ls -la "$1"
