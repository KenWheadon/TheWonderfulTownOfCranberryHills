# deliver.sh scene : verify and copy with a temporary name, then rename
cd ~/w/g6/out; D=~/w/share; s=$1; mkdir -p $D/clips $D/src/group6
ffprobe -v error -select_streams v -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,nb_frames:format=duration -of csv=p=0 $s.mp4
ffprobe -v error -show_entries stream=sample_rate,channels:format=duration -of csv=p=0 ${s}_sfx.wav; ffmpeg -i ${s}_sfx.wav -af volumedetect -f null - 2>&1 | grep max_volume | sed 's/.*max/max/'
for f in $s.mp4 $s.json ${s}_sfx.wav $s.jpg; do cp $f $D/clips/.tmp_$f && mv $D/clips/.tmp_$f $D/clips/$f; done
cp ~/w/g6/*.py ~/w/g6/*.sh $D/src/group6/; mkdir -p $D/src/group6/tag; cp ~/w/sm/{film,base_sm,fx,batch,sheet}.py ~/w/sm/b.sh $D/src/group6/tag/
sleep 10; for f in $s.mp4 ${s}_sfx.wav $s.jpg; do a=$(ffmpeg -v error -i $f -f md5 -); b=$(ffmpeg -v error -i $D/clips/$f -f md5 -); [ "$a" = "$b" ] && echo same $f || echo DIFFERENT $f; done; cat $s.json
