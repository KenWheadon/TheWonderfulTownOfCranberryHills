#!/bin/bash
# strips.sh FPS SHOTS... : tiny moving strips, to check the movement
cd "$(dirname "$0")"; F=$1; shift
printf "%s\n" "$@" | xargs -P 4 -I{} sh -c 'A=$(../venv/bin/python -c "import bpy,shots;s=[x for x in shots.SHOTS if x[\"id\"]==\"{}\"][0][\"s\"];print(\",\".join(str(round(i/'$F',3)) for i in range(int(s*'$F'))))" | tail -1); rm -rf ../out/strip/{}; ../venv/bin/python film.py strip --shot {} --at $A --threads 1 > ../log/s_{}.log 2>&1 || echo FAIL {}'
