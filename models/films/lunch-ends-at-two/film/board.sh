#!/bin/bash
# board.sh S01 S02 ... : storyboard stills, three at a time
cd ~/w; printf '%s\n' "$@" | xargs -P3 -I{} sh -c 'venv/bin/python film/film.py board --shot {} --threads 2 > log/b_{}.log 2>&1 || (echo FAIL {}; grep -E "Error|File \"~/w/film" log/b_{}.log | tail -4)'
