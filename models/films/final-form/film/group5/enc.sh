# enc.sh scene : encode, contact sheet, sound, copy to the shared folder under a temporary name, rename, read back
cd ~/w; s=$1; O=~/w/share/clips; v/bin/python g5/sfx.py $s | cut -c1-80
n=$(v/bin/python -c "import json;e=json.load(open('$s/edit.json'))[-1];print(e[1]+e[2])"); [ "$(ls $s/fr/*.jpg|wc -l)" = $n ] || { echo "frames $(ls $s/fr/*.jpg|wc -l) of $n"; exit 1; }
FF=$(command -v ffmpeg || v/bin/python -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())")
$FF -y -v error -framerate 24 -i $s/fr/%05d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 14 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $s/$s.mp4
v/bin/python - $s <<'P'
import sys,json,cv2,numpy as np
s=sys.argv[1];E=json.load(open(f'{s}/edit.json'));q=[]
for n,a,k in E:
    i=cv2.resize(cv2.imread(f'{s}/fr/{a+int(k*.55):05d}.jpg'),(480,270),interpolation=cv2.INTER_AREA);cv2.putText(i,f'{n} {a/24:.1f}s',(8,262),0,.5,(255,255,255),1,16);q.append(i)
while len(q)%4:q.append(q[0]*0)
cv2.imwrite(f'{s}/{s}.jpg',np.vstack([np.hstack(q[i:i+4]) for i in range(0,len(q),4)]))
P
mkdir -p $O $O/../src/group5; for f in $s.mp4 $s.json ${s}_sfx.wav $s.jpg; do cp $s/$f $O/.tmp5_$f && mv $O/.tmp5_$f $O/$f; done; cp g5/*.py g5/*.sh $O/../src/group5/
sleep 10; for f in $s.mp4 ${s}_sfx.wav; do [ "$($FF -v error -i $s/$f -c copy -f md5 -)" = "$($FF -v error -i $O/$f -c copy -f md5 -)" ] && echo "ok $f"; done; cmp $s/$s.json $O/$s.json; $FF -i $O/$s.mp4 2>&1 | grep -E "Duration|Video:"
