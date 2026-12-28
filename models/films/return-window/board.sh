#!/bin/bash
# board.sh JOBS shots... : quick stills for the storyboard
j=$1; shift; printf '%s\n' "$@" | timeout 580 xargs -P $j -I% sh -c '~/w/venv/bin/python ~/w/film/film.py board --shot % > ~/w/t/b_%.txt 2>&1 || echo FAIL %'
