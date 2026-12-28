# run.sh SCENE shots seconds : full frames, 4 processes, resumable
cd ~/w/g6;export SCENE=$1 SH=$2 NOTEX=1;rm -rf $SCENE/cl/*;for i in 0 1 2 3;do ~/w/v/bin/python $SCENE.py run $i $3 > $SCENE/lb$i.txt 2>&1 & done;wait;grep -h -A9 Traceback $SCENE/lb?.txt;ls $SCENE/ex/*.exr|wc -l
