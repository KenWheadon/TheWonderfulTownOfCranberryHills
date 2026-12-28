#!/bin/bash
# chunk.sh : every picture, four shots at once, longest first; safe to stop and start again
cd ~/w/film; export RENDER=1; mkdir -p ../log
python -c "
import bpy; from shots import SHOTS; import os
for s in sorted(SHOTS,key=lambda s:-s['s']):
    if any(not os.path.exists(f\"../out/draft/{s['id']}/{i:04d}.png\") for i in range(1,round(s['s']*24)+1)): print(s['id'])" | xargs -P4 -I{} sh -c 'nice python film.py draft --shot {} --threads 1 >> ../log/d_{}.log 2>&1 || echo {} >> ../log/fail.txt'; echo DONE
