# TT.sh film.py width shots(groups) : renders the groups side by side, then all effects on 4 cores
export NOTEX=1;cd ~/w;F=$1;W=$2;shift 2
for g in "$@"; do (v/bin/python $F test $W 4 $g 2>&1 | grep -E "Error|line [0-9]|^OK|assert" | grep -v "CUEW\|Deprec") & done; wait
echo "$@"|tr ' ,' '\n\n'|sed '/@/!s/$/@0.5/'|tr '@' '_'|xargs -P4 -n1 v/bin/python fx.py still
