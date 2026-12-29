# chunk.sh [SKIP ids...]: draft render, three shots at once, one process per shot; safe to stop and start again
cd /home/claude/w/i-saw-that; SKIP="$*" .venv/bin/python - 2>/dev/null <<'P' | grep '^S' | xargs -P3 -I{} sh -c '.venv/bin/python film/film.py draft --shot {} --threads 2 >> log/d_{}.log 2>&1 || echo {} >> log/fail.txt'
import bpy,sys,os; sys.path.insert(0,'film')
from shots import SHOTS
for s in sorted(SHOTS,key=lambda s:-s['s']):
    if s['id'] not in os.environ['SKIP'].split() and any(not os.path.exists(f"out/draft/{s['id']}/{i:04d}.png") for i in range(1,round(s['s']*24)+1)): print(s['id'])
P
