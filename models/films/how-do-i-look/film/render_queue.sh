#!/bin/bash
# queue.sh MODE THREADS SHOT... : renders shots one after another; several of these can share one list, each shot is taken once
M=$1; T=$2; shift 2; cd "$(dirname "$0")"
for s in "$@"; do mkdir ../log/lock_${M}_$s 2>/dev/null || continue; nice -n ${NICE:-5} ~/w/venv/bin/python film.py $M --shot $s --threads $T >> ../log/${M}_$s.log 2>&1; done
