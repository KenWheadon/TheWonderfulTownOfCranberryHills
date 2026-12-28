cd ~/w;W=$1;shift;export NOTEX=1
for g in "$@"; do n=$(echo $g|tr ',' '\n'|sed '/@/!s/$/@0.5/'|tr '@' '_'|tr '\n' ' '); (v/bin/python film.py test $W 4 $g 2>&1 | grep -E "Error|line [0-9]|^OK" | grep -v "CUEW\|Deprec"; v/bin/python fx.py still $n 2>&1|tail -3) & done; wait
