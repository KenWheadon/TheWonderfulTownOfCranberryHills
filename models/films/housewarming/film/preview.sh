#!/bin/bash
# preview.sh : every picture at 640x360 with few samples, three shots at once, longest first. A quick look at the motion before the draft
cd "$(dirname "$0")"; mkdir -p ../log
python -c "import bpy
from shots import SHOTS
for s in sorted(SHOTS,key=lambda s:-s['s']): print(s['id'])" | xargs -P3 -I{} sh -c 'nice python film.py test --res 640x360 --spp 3 --shot {} --threads 2 >> ../log/t_{}.log 2>&1 || echo {} >> ../log/fail.txt'; echo DONE
