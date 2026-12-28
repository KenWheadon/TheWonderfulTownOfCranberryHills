# T.sh script.py width shots@u ... : each argument is one process (max 4), then fire, grading
cd ~/w;S=$1;W=$2;shift 2;export NOTEX=1
for g in "$@"; do n=$(echo $g|tr ',' '\n'|sed '/@/!s/$/@0.5/'|tr '@' '_'|tr '\n' ' '); (v/bin/python $S test $W 4 $g 2>&1 | grep -E "Error|line [0-9]|^OK" | grep -v "CUEW\|Deprec"; timeout 60 v/bin/python fx.py still $n 2>&1|tail -3) & done; wait
