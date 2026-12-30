#!/bin/bash
# motion_queue.sh SHOT... : small pictures, every 6th, to look at how a shot moves. Three workers share the list
cd "$(dirname "$0")/.."; mkdir -p log/m; rm -rf log/m/*
work(){ for s in "$@"; do mkdir log/m/$s 2>/dev/null || continue; nice python3 film/film.py test --shot $s --every ${EV:-6} --res 320x180 --spp 4 --threads 2 >> log/t_$s.log 2>&1; done; }
for i in 1 2 3; do work "$@" & sleep 1; done; wait; echo finished > log/m/done
