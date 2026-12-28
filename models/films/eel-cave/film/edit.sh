cd ~/w
V="scale=1280:720:flags=lanczos,eq=gamma=1.12,unsharp=5:5:0.35:3:3:0,format=yuv420p"
ffmpeg -y -v error -framerate 24 -i fr/%05d.jpg -i mix.wav -vf "$V" -c:v libx264 -preset medium -crf 18 -maxrate 3M -bufsize 6M -c:a aac -b:a 192k -ar 48000 -t 71.083 -movflags +faststart film.mp4
