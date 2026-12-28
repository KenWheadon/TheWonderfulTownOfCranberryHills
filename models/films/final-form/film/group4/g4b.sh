# g4b.sh SCENE seconds [shots] : resumable 4-process render
cd ~/w;export NOTEX=1;rm -rf g4/$1/cl;for i in 0 1 2 3;do v/bin/python g4_$1.py batch $i $2 $3 > g4/$1/lb$i.txt 2>&1 & done;wait;grep -h -A9 Traceback g4/$1/lb?.txt;echo "$1 $(ls g4/$1/ex/*.exr|wc -l) frames"
