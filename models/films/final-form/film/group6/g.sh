# g.sh SCENE width list... : test frames in parallel, then fx
cd ~/w/g6;export SCENE=$1 NOTEX=1;W=$2;shift 2
for g in "$@"; do n=$(echo $g|tr ',' '\n'|sed '/@/!s/$/@0.5/'|tr '@' '_'|tr '\n' ' '); (~/w/v/bin/python $SCENE.py test $W $g 2>&1 | grep -E "Error|line [0-9]|^OK" | grep -v "CUEW\|Deprec"; ~/w/v/bin/python fx.py still $n 2>&1|tail -3) & done; wait
