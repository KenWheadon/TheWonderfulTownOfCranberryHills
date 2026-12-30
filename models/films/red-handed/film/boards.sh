#!/bin/bash
# boards.sh SHOT... : one still per board time, three at a time
cd "$(dirname "$0")"; mkdir -p ../log; printf '%s\n' "$@" | xargs -P 3 -I{} sh -c 'rm -f ../out/board/{}/*.png; ${PY:-python} film.py board --shot {} --res 640x360 --spp 6 --threads 2 > ../log/b_{}.log 2>&1 || { echo FAIL {}; tail -4 ../log/b_{}.log; }'
