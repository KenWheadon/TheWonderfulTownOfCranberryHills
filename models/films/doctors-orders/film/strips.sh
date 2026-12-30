#!/bin/bash
# strips.sh SHOT... : small moving tests, every 4th picture
cd ~/w/film; S="$@"; [ -z "$S" ] && S=$(python -c "from shots import SHOTS; print(*[s['id'] for s in SHOTS])" 2>/dev/null | tail -1)
export MB=1 GB=1; echo $S | tr ' ' '\n' | xargs -P 4 -I{} sh -c 'rm -rf ../out/test/{}; python film.py test --shot {} --threads 1 --spp 1 --res 320x180 --every ${EV:-4} > ../log/t_{}.txt 2>&1; grep -A12 -m1 "FAILED\|Traceback" ../log/t_{}.txt | tail -8'
