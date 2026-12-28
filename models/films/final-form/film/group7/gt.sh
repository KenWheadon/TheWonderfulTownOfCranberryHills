# gt.sh film.py width shot@u,... shot@u,... : test frames through fx
cd ~/w;F=$1;W=$2;shift 2;export NOTEX=1
for g in "$@"; do n=$(echo $g|tr ',' '\n'|sed '/@/!s/$/@0.5/'|tr '@' '_'|tr '\n' ' '); (v/bin/python $F test $W 4 $g 2>&1 | grep -E "Error|line [0-9]|^OK" | grep -v "CUEW\|Deprec"; v/bin/python fx.py still $n 2>&1|tail -3) & done; wait
