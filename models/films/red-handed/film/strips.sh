#!/bin/bash
# strips.sh SHOT... : small moving test, every 4th picture, three at a time
cd "$(dirname "$0")"; printf '%s\n' "$@" | xargs -P 3 -I{} sh -c 'rm -f ../out/test/{}/*.png; ${PY:-/home/claude/venv/bin/python} film.py test --shot {} --every 4 --threads 2 > ../log/t_{}.log 2>&1 || { echo FAIL {}; tail -4 ../log/t_{}.log; }'
