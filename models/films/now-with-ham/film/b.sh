#!/bin/bash
# b.sh S01 S02 ... : board stills, three at a time, small
cd "$(dirname "$0")"; RES=${RES:-640x360}; SPP=${SPP:-5}
printf '%s\n' "$@" | xargs -P 3 -I{} sh -c "rm -rf ../out/board/{}; python film.py board --shot {} --res $RES --spp $SPP > ../out/{}.log 2>&1; grep -A12 'Traceback\|FAILED' ../out/{}.log | tail -14"
