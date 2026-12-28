# R.sh film.py seconds : 4 workers on the missing frames of $SH
cd ~/w;rm -rf cl;mkdir cl;export NOTEX=1;for i in ${WK:-0};do v/bin/python batch1.py $1 $i $2 > lb_${1%.py}$i.txt 2>&1 & done;wait;grep -h -A9 Traceback lb_*.txt;ls ex/*.exr|wc -l
