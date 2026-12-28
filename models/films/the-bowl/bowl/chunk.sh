#!/bin/bash
# chunk.sh SECONDS SHOTS...: render missing draft frames, 3 shots at a time, stopping cleanly between frames when time is up
cd "$(dirname "$0")"; export RENDER_UNTIL=$(($(date +%s)+$1)); shift; mkdir -p ~/w/t/log
run(){ n=$(~/w/venv/bin/python -c "import bpy;from shots import SHOTS;print(next(round(s['s']*24) for s in SHOTS if s['id']=='$1'))" | tail -1)
[ $(ls ~/w/out/draft/$1 2>/dev/null | wc -l) -ge $n ] && return; [ $((RENDER_UNTIL-$(date +%s))) -lt 90 ] && return
~/w/venv/bin/python film.py draft --shot $1 >~/w/t/log/dr_$1.txt 2>&1 || echo FAIL $1 >>~/w/t/fail.txt; }; export -f run
printf '%s\n' "$@" | xargs -P ${P:-3} -I{} bash -c 'run {}'
echo "$(find ~/w/out/draft -name '*.png' | wc -l) frames"; cat ~/w/t/fail.txt 2>/dev/null; true
