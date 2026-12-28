#!/bin/bash
# some.sh S01 S02 ... : draft render of these shots only, three at once
cd ~/w; printf '%s\n' "$@" | xargs -P3 -I{} sh -c 'venv/bin/python film/film.py draft --shot {} --threads 2 >> log/d_{}.log 2>&1 || echo {} >> log/fail.txt'; echo DONE
