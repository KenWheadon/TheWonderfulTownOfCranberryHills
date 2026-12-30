#!/bin/bash
# hd.sh AD ids... : the real render at 1280x720 into out/AD/hd, whatever is missing, three shots at once; safe to stop and start again
cd ~/w; export AD=$1; shift; mkdir -p log
printf '%s\n' "$@" | xargs -P3 -I{} sh -c 'python film/film.py draft --res 1280x720 --out ~/w/out/$AD/hd --shot {} --threads 2 >> log/h_${AD}_{}.log 2>&1 || echo $AD {} >> log/fail.txt'
