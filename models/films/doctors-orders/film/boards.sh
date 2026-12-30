#!/bin/bash
# boards.sh SHOT... : storyboard pictures, four at a time
cd ~/w/film; S="$@"; [ -z "$S" ] && S=$(python -c "from shots import SHOTS; print(*[s['id'] for s in SHOTS])" 2>/dev/null | tail -1)
export MB=2 GB=1; echo $S | tr ' ' '\n' | xargs -P 4 -I{} sh -c 'rm -f ../out/board/{}/*.png; python film.py board --shot {} --threads 1 --spp ${SPP:-3} --res 640x360 > ../log/b_{}.txt 2>&1; grep -A12 -m1 "FAILED\|Traceback" ../log/b_{}.txt | tail -8'
