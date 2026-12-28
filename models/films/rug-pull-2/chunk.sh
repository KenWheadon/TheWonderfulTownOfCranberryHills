#!/bin/bash
# chunk.sh SECONDS SHOTS...: render missing draft frames, 3 shots at a time, stopping cleanly between frames when time is up
cd ~/w; export RENDER_UNTIL=$(($(date +%s)+$1)); shift
run(){ n=$(~/w/.venv/bin/python -c "import bpy,sys;sys.path.insert(0,'rug2');from shots import SHOTS;print(next(round(s['s']*24) for s in SHOTS if s['id']=='$1'))" | tail -1)
[ $(ls out2/draft/$1 2>/dev/null | wc -l) -ge $n ] && return; [ $((RENDER_UNTIL-$(date +%s))) -lt 90 ] && return
~/w/.venv/bin/python rug2/film.py draft --shot $1 >t/dr_$1.txt 2>&1 || echo FAIL $1 >>t/fail.txt; }; export -f run
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'run {}'
echo "$(find out2/draft -name '*.png' | wc -l) frames"; cat t/fail.txt 2>/dev/null; tail -qn1 $(ls -t t/dr_*.txt | head -3)
