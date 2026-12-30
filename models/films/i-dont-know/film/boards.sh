#!/bin/bash
# boards.sh JOBS S01 S02 ... : stills, several shots at a time, small
cd "$(dirname "$0")"; J=$1; shift; printf '%s\n' "$@" | xargs -P $J -I{} sh -c '../../v/bin/python film.py board --shot {} --threads 2 ${RES:+--res $RES} ${SPP:+--spp $SPP} > ../log/b_{}.txt 2>&1; grep -i "FAILED\|Error" ../log/b_{}.txt | head -3 | sed "s/^/{} /"'
