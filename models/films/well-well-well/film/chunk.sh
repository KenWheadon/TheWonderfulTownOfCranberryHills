#!/bin/bash
# chunk.sh [Sxx ...]: draft render, three shots at once; safe to stop and start again
cd ~/w; [ $# = 0 ] && set -- $(grep -o "^shot('S[0-9]*'" film/shots.py | cut -d"'" -f2); printf '%s\n' "$@" | xargs -P3 -I{} sh -c '.venv/bin/python film/film.py draft --shot {} --threads 2 >> t/log/d_{}.log 2>&1 || echo {} >> t/log/fail.txt'; echo DONE
