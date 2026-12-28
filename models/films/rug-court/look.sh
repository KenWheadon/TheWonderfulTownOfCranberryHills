#!/bin/bash
# look.sh JOBS S10:1.2,3 ... : quick test frames in out/t1
j=$1; shift; printf '%s\n' "$@" | timeout 580 xargs -P $j -I{} bash -c 'x={}; ~/w/venv/bin/python ~/w/film/film.py board --out ~/w/out/t1 --spp 5 --res 640x360 --shot ${x%%:*} --at ${x##*:} > ~/w/t/l_${x%%:*}.txt 2>&1 || echo FAIL $x'
