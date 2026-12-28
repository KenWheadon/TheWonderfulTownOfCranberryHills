# edit.sh : frames + mastered mix -> master and phone copy
cd ~/w; ffmpeg -y -v error -framerate 24 -i fr/%05d.jpg -i mix.wav -vf "scale=1280:720:flags=lanczos,unsharp=5:5:0.35:3:3:0,format=yuv420p" -c:v libx264 -preset medium -crf 18 -maxrate 6M -bufsize 12M -c:a aac -b:a 256k -ar 48000 -t 60 -movflags +faststart goose-toothpaste.mp4
