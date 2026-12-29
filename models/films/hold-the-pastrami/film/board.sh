#!/bin/bash
# board.sh "S01 S02 ..." : stills, three shots at a time
cd ~/w; echo "$1" | tr ' ' '\n' | xargs -P3 -I{} sh -c 'timeout 400 venv/bin/python film/film.py board --shot {} --threads 2 --res 640x360 --spp 8 '"$2"' > log/b_{}.log 2>&1 || (echo FAIL {}; grep -A1 "Error\|line " log/b_{}.log | cut -c1-240 | tail -5)'
