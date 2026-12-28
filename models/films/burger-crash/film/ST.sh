# ST.sh out names... : fx in 4 procs then sheet
cd ~/w; o=$1; shift; echo "$@" | tr ' ' '\n' | xargs -P4 -n2 v/bin/python fx.py still; v/bin/python sheet.py $o "$@"
