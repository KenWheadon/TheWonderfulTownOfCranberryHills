#!/bin/bash
# hd.sh AD ids... : the real render at 960x540 into out/AD/hd, whatever is missing, four shots at once; safe to stop and start again
cd ~/w; export AD=$1; shift; mkdir -p log
printf '%s\n' "$@" | xargs -P4 -I{} sh -c 'python film/film.py draft --res 960x540 --out ~/w/out/$AD/hd --shot {} --threads 1 >> log/h_${AD}_{}.log 2>&1 || echo $AD {} >> log/fail.txt'
