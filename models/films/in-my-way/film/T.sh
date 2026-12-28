# T.sh width shots... : test frames in 2 workers, then fire + smoke
cd ~/w;W=$1;shift;export NOTEX=1;i=0
for g in "$@"; do (TH=2 v/bin/python film.py test $W 4 $g 2>&1 | grep -E "Error|line [0-9]|^OK" | grep -v CUEW; v/bin/python fx.py still $(echo $g|tr ',@' ' _') 2>&1|tail -4) & i=$((i+1)); [ $((i%2)) = 0 ] && wait; done; wait
