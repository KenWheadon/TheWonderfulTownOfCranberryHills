#!/bin/bash
# strip.sh S01 ... : 6 pictures a second of each shot, small
cd "$(dirname "$0")"; printf '%s\n' "$@" | xargs -P 3 -I{} sh -c "rm -rf ../out/test/{}; python film.py test --shot {} --every ${EV:-4} --res 384x216 --spp 3 > ../out/{}.tlog 2>&1; grep -A12 'Traceback\|FAILED' ../out/{}.tlog | tail -14; echo {} ok"
