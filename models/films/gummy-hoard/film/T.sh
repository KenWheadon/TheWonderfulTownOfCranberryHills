# T.sh width spp a,b,c d,e,f ... : each group is one process
w=$1;s=$2;shift 2;for g in "$@";do ../v/bin/python film.py test $w $s 1 $g 2>&1 | grep -E "^OK|Error|line [0-9]|^frames|^hoard|^coat" | grep -v Depre & done;wait
