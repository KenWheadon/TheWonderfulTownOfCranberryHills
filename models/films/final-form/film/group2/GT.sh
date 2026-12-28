# GT.sh scene width shot@u,... : test frames, one process per group (at most 4)
export SCN=$1;W=$2;shift 2;cd ~/w
for g in "$@"; do n=$(echo $g|tr ',' '\n'|sed '/@/!s/$/@0.5/'|tr '@' '_'|tr '\n' ' '); (NOTEX=1 v/bin/python $SCN/$SCN.py test $W 3 $g 2>&1 | grep -E "Error|line [0-9]|^OK"|grep -v "CUEW\|Deprec"; v/bin/python gfx.py still $n 2>&1|tail -1) & done; wait
