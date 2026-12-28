#!/bin/bash
# batch.sh SECONDS : renders what is still missing, three shots at once, and stops by itself after SECONDS
cd ~/w; export RENDER_UNTIL=$(( $(date +%s) + $1 ))
one(){ [ $(date +%s) -ge $((RENDER_UNTIL-25)) ] && return; venv/bin/python film/film.py draft --shot $1 --threads 2 >> log/d_$1.log 2>&1 || echo $1 >> log/fail.txt; }; export -f one
for i in ${SHOTS:-$(seq 18)}; do s=$(printf S%02d $i); n=$(venv/bin/python -c "import sys;sys.path.insert(0,'film');import bpy;from shots import SHOTS;print([round(x['s']*24) for x in SHOTS if x['id']=='$s'][0])"); [ $(ls out/draft/$s/0*.png 2>/dev/null | wc -l) -lt $n ] && echo $s; done | xargs -P3 -I{} bash -c 'one {}'
ls out/draft/*/0*.png | wc -l; cat log/fail.txt 2>/dev/null; true
