#!/bin/bash
# draft.sh [shots]: renders missing draft frames, 3 shots at a time
cd ~/w; run(){ ~/w/.venv/bin/python rug2/film.py draft --shot $1 >t/dr_$1.txt 2>&1 || echo FAIL $1 >>t/fail.txt; }; export -f run
printf '%s\n' "${@:-}" | xargs -P 3 -I{} bash -c 'run {}'
