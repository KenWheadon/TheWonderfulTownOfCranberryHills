#!/bin/bash
# b.sh AD ids... : test stills, three at once. AD=mel|din|sho
cd ~/w; A=$1; shift; mkdir -p log; export AD=$A; [ $# = 0 ] && set -- $(python -c "import bpy,sys; sys.path.insert(0,'film')
from shots import SHOTS; print(*[s['id'] for s in SHOTS])" 2>/dev/null | tail -1)
printf '%s\n' "$@" | xargs -P3 -I{} sh -c 'x={}; s=${x%%:*}; at=""; [ "$x" != "$s" ] && at="--at ${x##*:}"; timeout 280 python film/film.py board --shot $s $at --out out/'$A' --threads 2 > log/'$A'_$s.log 2>&1 || (echo FAIL $s; grep -a "Error\|line" log/'$A'_$s.log | tail -4)'
