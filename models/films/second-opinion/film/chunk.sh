# chunk.sh : draft render, three shots at once, one process per shot; safe to stop and start again
cd ~/w; .venv/bin/python - 2>/dev/null <<'P' | grep '^S' | xargs -P3 -I{} sh -c '.venv/bin/python film/film.py draft --shot {} --threads 2 >> log/d_{}.log 2>&1 || echo {} >> log/fail.txt'
import bpy,sys; sys.path.insert(0,'film')
from shots import SHOTS
for s in sorted(SHOTS,key=lambda s:-s['s']): print(s['id'])
P
