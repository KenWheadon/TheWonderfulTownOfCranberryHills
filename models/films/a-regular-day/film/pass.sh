# pass.sh EVERY shot... : fills in draft frames, skipping those already done
cd ~/w/film; e=$1; shift
for s in $@; do timeout 3000 ~/w/venv/bin/python film.py draft --shot $s --threads 2 --every $e 2>&1 | grep --line-buffered -E "^S[0-9]|^built|Error|line [0-9]+"; done; echo PASSDONE $e
