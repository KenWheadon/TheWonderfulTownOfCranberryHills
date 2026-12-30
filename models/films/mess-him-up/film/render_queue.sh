#!/bin/bash
# render_queue.sh SHOT... : the long render. Three workers share the list and each shot is taken once (log/lock_SHOT; delete it to render that shot again). Pictures that exist are kept
cd "$(dirname "$0")/.."; mkdir -p log
work(){ for s in "$@"; do mkdir log/lock_$s 2>/dev/null || continue; for k in 1 2 3; do nice ${PY:-python} film/film.py draft --shot $s --threads 2 >> log/d_$s.log 2>&1 && break; done; done; }
for i in $(seq ${N:-3}); do work "$@" & sleep 2; done; wait
