#!/bin/bash
# test.sh "S02 .3,1,2" ... : small quick pictures at given times
cd ~/w; printf '%s\n' "$@" | xargs -P3 -L1 sh -c 'venv/bin/python film/film.py draft --shot $0 --at $1 --res 480x270 --spp 4 --out ~/w/out/t --threads 2 > log/t_$0.log 2>&1 || (echo FAIL $0; tail -3 log/t_$0.log)'
