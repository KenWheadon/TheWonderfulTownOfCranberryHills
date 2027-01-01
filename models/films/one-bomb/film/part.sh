#!/bin/bash
# part.sh SECONDS : renders what is still missing for that long, three shots at once, then stops by itself
cd ~/w; export RENDER_UNTIL=$(( $(date +%s) + $1 ))
venv/bin/python - <<'P' | xargs -P3 -I{} sh -c '[ $(date +%s) -lt $((RENDER_UNTIL-45)) ] && { venv/bin/python film/film.py draft --shot {} --threads 2 >> log/d_{}.log 2>&1 || echo {} >> log/fail.txt; }; true'
import bpy,sys,os; sys.path.insert(0,'film')
from shots import SHOTS
for s in SHOTS:
    if any(not os.path.exists(f"out/draft/{s['id']}/{i:04d}.png") for i in range(1,round(s['s']*24)+1)): print(s['id'])
P
ls out/draft/S*/0*.png | wc -l; cat log/fail.txt 2>/dev/null; true
