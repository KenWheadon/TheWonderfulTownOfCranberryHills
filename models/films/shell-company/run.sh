#!/bin/bash
# run.sh JOBS SECONDS shots... : draft pictures, stops starting new ones after SECONDS
j=$1; export RENDER_UNTIL=$(($(date +%s)+$2)); shift 2
printf '%s\n' "$@" | xargs -P $j -I% sh -c '~/w/venv/bin/python ~/w/film/film.py draft --shot % > ~/w/t/dr_%.txt 2>&1 || echo FAIL % >> ~/w/t/fail.txt'
