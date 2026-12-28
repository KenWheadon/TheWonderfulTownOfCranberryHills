cd ~/w
ffmpeg -y -v error -framerate 24 -i fr/%05d.jpg -i mix.wav -vf "hqdn3d=1:1:3:3,scale=1280:720:flags=lanczos,unsharp=5:5:0.45,format=yuv420p" -c:v libx264 -preset slow -crf 19 -c:a aac -b:a 192k -movflags +faststart -shortest "$1"
