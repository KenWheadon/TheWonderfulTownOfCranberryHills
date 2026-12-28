cd ~/w;export NOTEX=1;D=cl/$(date +%s);for i in 0 1 2 3;do v/bin/python batch.py $i $D > lb$i.txt 2>&1 & done;wait
