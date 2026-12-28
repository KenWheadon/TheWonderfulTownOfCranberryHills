#!/bin/bash
# frames + end title + mix -> movie. usage: edit.sh out.mp4 [crf]
cd ~/w; N=1675; [ "$(ls fr/*.jpg | wc -l)" = "$N" ] || { echo "missing frames: $(ls fr/*.jpg | wc -l) of $N"; exit 1; }
~/w/v/bin/python - <<'P'
from kit import font
from PIL import Image,ImageDraw
im=Image.new('RGB',(1280,720),(14,15,17));d=ImageDraw.Draw(im);d.text((640,330),'GUMMY MONEY',font=font(80),fill=(236,230,216),anchor='mm');d.text((640,415),'starring Dry Eye Eel',font=font(30,False),fill=(205,40,34),anchor='mm');im.save('title.png')
P
ffmpeg -y -v error -framerate 24 -i fr/%05d.jpg -loop 1 -framerate 24 -t 2.4 -i title.png -i mix.wav -filter_complex "[0:v]format=yuv420p[a];[1:v]fade=in:0:8,fade=out:46:11,format=yuv420p[b];[a][b]concat=n=2:v=1[v]" -map "[v]" -map 2:a -c:v libx264 -preset slow -crf ${2:-18} -pix_fmt yuv420p -color_range tv -c:a aac -b:a 224k -movflags +faststart -shortest "$1" && ls -la "$1"
