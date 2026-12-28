cd ~/w; O=~/w/out
ffmpeg -y -v error -framerate 24 -i fr/%05d.jpg -i mix.wav -vf "scale=1280:720:flags=lanczos,unsharp=5:5:0.35:3:3:0,format=yuv420p" -c:v libx264 -preset medium -crf ${1:-18} -maxrate ${2:-3M} -bufsize 6M -c:a aac -b:a 192k -ar 48000 -t 80 -movflags +faststart ${3:-force-of-habit}.mp4
