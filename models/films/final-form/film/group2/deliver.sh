# deliver.sh scene : fx pass if needed, encode, contact sheet, upload
set -e;export SCN=$1;S=$1;cd ~/w;O=~/w/share/clips
n=$(v/bin/python - <<P
import json;print(max(a+k for _,a,k in json.load(open('$S/edit.json'))) if '$S'!='b1' else 600)
P
)
[ $(ls $S/fr/*.jpg|wc -l) -eq $n ] || { echo "frames missing $S"; exit 1; }
ffmpeg -loglevel error -y -framerate 24 -i $S/fr/%05d.jpg -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:v libx264 -preset medium -crf 14 -movflags +faststart $S/$S.mp4
v/bin/python - <<P
import json;from PIL import Image,ImageDraw
S='$S';E=json.load(open(S+'/edit.json')) if S!='b1' else [[a,b,c] for a,b,c in(('logo',50,2),('room',110,2),('burger',200,2),('fries',280,2),('counter',340,2),('free',440,2),('please',540,2))]
c=4;w=480;h=270;im=Image.new('RGB',(c*w,-(-len(E)//c)*h));d=ImageDraw.Draw(im)
for i,(m,a,k) in enumerate(E):im.paste(Image.open(f'{S}/fr/{a+int(k*.6):05d}.jpg').resize((w,h)),(i%c*w,i//c*h));d.text((i%c*w+6,i//c*h+4),m,fill=(255,255,0))
im.save(f'{S}/{S}.jpg',quality=88)
if S=='b1':json.dump({'lines':[['b1_01',15.15],['b1_02',21.55]]},open('b1/lines.json','w'))
P
cp $S/lines.json $S/$S.json
for f in $S.mp4 $S.json ${S}_sfx.wav $S.jpg;do cp $S/$f $O/.tmp_$f;mv $O/.tmp_$f $O/$f;done
mkdir -p $O/../src/group2/$S;cp $S/*.py $O/../src/group2/$S/;cp gfilm.py gfx.py gsfx.py GB.sh GT.sh deliver.sh $O/../src/group2/
ffprobe -v error -show_entries stream=width,height,nb_frames,duration,pix_fmt -of csv $O/$S.mp4;ls -la $O
