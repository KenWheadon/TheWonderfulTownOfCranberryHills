w=$1;s=$2;shift 2;for g in "$@";do ../v/bin/python film.py test $w $s 1 $g 2>&1 | grep -E "^OK|Error|line [0-9]|^frames" | grep -v Depre & done;wait
