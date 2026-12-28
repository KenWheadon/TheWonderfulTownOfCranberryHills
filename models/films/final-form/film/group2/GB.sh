# GB.sh scene seconds : resumable 4-process render of a scene
export SCN=$1 NOTEX=1;cd ~/w;rm -rf $SCN/cl;mkdir -p $SCN/cl
for i in 0 1 2 3;do v/bin/python $SCN/$SCN.py batch $i $2 > $SCN/lb$i.txt 2>&1 & done;wait;grep -h -A9 Traceback $SCN/lb?.txt|head -20;ls $SCN/ex/*.exr|wc -l
