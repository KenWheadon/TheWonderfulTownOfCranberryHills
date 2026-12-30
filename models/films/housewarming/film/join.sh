#!/bin/bash
# join.sh [draft|test] : the film. Cuts the pictures by edit.py, makes the sound, joins the two.
# draft: run chunk.sh first; makes housewarming.mp4 and the phone copy. test: run preview.sh first; makes housewarming-preview.mp4
set -e
M=${1:-draft}
cd "$(dirname "$0")" && python join.py $M && python mix.py ../out/mix.wav
cd ../out
if [ "$M" = test ]; then
  ffmpeg -v error -y -framerate 24 -i seq/%05d.png -i mix.wav -vf format=yuv420p -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 160k -shortest -movflags +faststart housewarming-preview.mp4; exit
fi
V="-framerate 24 -i seq/%05d.png"; X="-vf scale=1920:1080:flags=lanczos,unsharp=5:5:.35:3:3:0,format=yuv420p -c:v libx264 -preset slow -b:v 3500k -maxrate 10500k -bufsize 14000k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile pass -an -f null /dev/null
ffmpeg -v error -y $V -i mix.wav $X -pass 2 -passlogfile pass -c:a aac -b:a 192k -shortest -movflags +faststart housewarming.mp4
# the small copy for a phone, about 15 MB
ffmpeg -v error -y -i housewarming.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset slow -b:v 1300k -c:a aac -b:a 160k -movflags +faststart housewarming-phone.mp4
