# run.sh MODE THREADS shot shot ... : renders shots one after another
cd ~/w/film; m=$1; n=$2; shift 2
for s in $@; do timeout 1000 ~/w/venv/bin/python film.py $m --shot $s --threads $n 2>&1 | grep --line-buffered -vE "INFO|Saved|Deprec|use_nodes|^ *$|parent_bone" | grep --line-buffered -E "^S|^built|Error|error|line [0-9]+" ; done
