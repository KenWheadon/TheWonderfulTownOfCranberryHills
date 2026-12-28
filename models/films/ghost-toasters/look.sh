#!/bin/bash
# look.sh SHOT[:t1,t2] ... : small test stills, three at a time
cd ~/w/gt; one(){ s=${1%%:*}; a=${1#*:}; [ "$a" = "$1" ] && x= || x="--at $a"; rm -rf ~/w/look/board/$s; ~/w/.venv/bin/python film.py board --shot $s $x --res ${RES:-640x360} --spp 10 --out ~/w/look >~/w/t/log/look_$s.txt 2>&1; grep -E "Error|error:|line [0-9]+, in|built" ~/w/t/log/look_$s.txt | tail -5; }; export -f one
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
