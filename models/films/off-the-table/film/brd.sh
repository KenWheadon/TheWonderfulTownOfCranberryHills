#!/bin/bash
# brd.sh RES SHOTS... : board pictures of several shots at once, four at a time, one core each
cd "$(dirname "$0")"; R=$1; shift; printf "%s\n" "$@" | xargs -P 4 -I{} sh -c "../venv/bin/python film.py board --shot {} --res $R --threads 1 > ../log/b_{}.log 2>&1 || echo FAIL {}"
