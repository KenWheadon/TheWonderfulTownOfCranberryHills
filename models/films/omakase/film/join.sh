# join.sh DRAFT_DIR OUT.mp4 : the frames each shot uses (`use` in shots.py) plus sound, into the movie
D=$1; T=$(mktemp -d); ~/w/.venv/bin/python - $D $T <<'P'
import sys,os,bpy; sys.path.insert(0,os.path.expanduser('~/w/film')); from shots import SHOTS; D,T=sys.argv[1:]; i=0; miss=[]
for s in SHOTS:
    a,b=s.get('use',(1,s['f']))
    for f in range(a,b+1):
        i+=1; p=os.path.abspath(f"{D}/{s['id']}/{f:04d}.png"); os.path.exists(p) or miss.append(p); os.symlink(p,f'{T}/{i:04d}.png')
print('frames',i,'missing',len(miss)); sys.exit(bool(miss))
P
[ $? = 0 ] || exit 1
~/w/.venv/bin/python ~/w/film/mix.py $T/mix.wav
ffmpeg -v error -y -framerate 24 -i $T/%04d.png -i $T/mix.wav -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart -t 15 "$2"
