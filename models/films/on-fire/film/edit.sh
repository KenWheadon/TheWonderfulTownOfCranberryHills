#!/bin/bash
# frames + end title + mix -> movie. usage: edit.sh out.mp4 [crf]
cd ~/w; [ "$(ls fr/*.jpg | wc -l)" = 1665 ] || { echo "missing frames"; exit 1; }
NOTEX= ~/w/v/bin/python - <<'P'
from PIL import Image,ImageDraw,ImageFont
import glob
def font(sz,b=True):
    c=sorted(f for f in glob.glob('/usr/share/fonts/truetype/**/*.ttf',recursive=True) if ('Bold' in f)==b and 'Italic' not in f and 'Oblique' not in f and('DejaVuSans' in f or 'Liberation' in f));return ImageFont.truetype(c[0],sz)
im=Image.new('RGB',(1280,720),(14,13,13));d=ImageDraw.Draw(im);d.text((640,300),'FINAL FORM',font=font(84),fill=(236,230,216),anchor='mm');d.text((640,384),'starring Mr. Finley',font=font(30,False),fill=(232,110,40),anchor='mm');d.text((640,560),"Please don't smoke.",font=font(28,False),fill=(170,165,155),anchor='mm');im.save('title.png')
P
ffmpeg -y -v error -framerate 24 -i fr/%05d.jpg -loop 1 -framerate 24 -t 3.2 -i title.png -i mix.wav -filter_complex "[0:v]format=yuv420p[a];[1:v]fade=in:0:8,fade=out:65:11,format=yuv420p[b];[a][b]concat=n=2:v=1[v]" -map "[v]" -map 2:a -c:v libx264 -preset slow -crf ${2:-17} -pix_fmt yuv420p -color_range tv -c:a aac -b:a 224k -movflags +faststart -shortest "$1" && ls -la "$1"
