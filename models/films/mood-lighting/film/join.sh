#!/bin/bash
# join.sh: the finished film. Cuts the pictures by edit.py, makes the sound, and joins the two. Run chunk.sh first.
set -e
cd ~/w/film && python join.py && python mix.py ../out/mix.wav
cd ~/w/out
V="-framerate 24 -i seq2/%05d.png"; X="-vf scale=1920:1080:flags=lanczos,unsharp=5:5:.35:3:3:0,format=yuv420p -c:v libx264 -preset slow -b:v 3500k -maxrate 10500k -bufsize 14000k"
ffmpeg -v error -y $V $X -pass 1 -passlogfile pass -an -f null /dev/null
ffmpeg -v error -y $V -i mix.wav $X -pass 2 -passlogfile pass -c:a aac -b:a 192k -shortest -movflags +faststart mood-lighting.mp4
# the small copy that is in the repository, under 20 MB
ffmpeg -v error -y -i mood-lighting.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset slow -b:v 1000k -c:a aac -b:a 160k -movflags +faststart mood-lighting-phone.mp4
