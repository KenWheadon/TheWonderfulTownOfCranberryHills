cd ~/w;export NOTEX=1;W=$1;shift
for g in "$@"; do n=$(echo $g|tr ',' '\n'|tr '@' '_'|tr '\n' ' '); (v/bin/python cv.py test $W 3 $g > lt_${g%%[@,]*}.txt 2>&1; grep -E "Error|line [0-9]|^OK" lt_${g%%[@,]*}.txt| grep -v "Deprec"; v/bin/python fx.py still $n 2>&1|tail -3) & done; wait
