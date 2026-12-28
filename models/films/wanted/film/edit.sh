cd ~/w
v/bin/python - <<'P'
from PIL import Image,ImageDraw,ImageFont
f=lambda b,s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
im=Image.new('RGB',(1280,720),(14,15,17));d=ImageDraw.Draw(im);d.text((640,330),'WANTED',font=f(1,92),fill=(236,230,216),anchor='mm');d.text((640,425),'starring Mr. Finley',font=f(0,30),fill=(222,96,44),anchor='mm');im.save('title.png');Image.new('RGB',(1280,720),(0,0,0)).save('black.png')
P
V="scale=1280:720:flags=lanczos,eq=gamma=1.10,unsharp=5:5:0.35:3:3:0,format=yuv420p"
ffmpeg -y -v error -framerate 24 -i fr/%05d.jpg -loop 1 -framerate 24 -t 0.75 -i black.png -loop 1 -framerate 24 -t 2.45 -i title.png -i mix.wav -filter_complex "[0:v]$V[a];[1:v]format=yuv420p[k];[2:v]fade=out:47:11,format=yuv420p[b];[a][k][b]concat=n=3:v=1[v]" -map "[v]" -map 3:a -c:v libx264 -preset medium -crf 18 -maxrate 3M -bufsize 6M -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest film.mp4
