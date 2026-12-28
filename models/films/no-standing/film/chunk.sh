# chunk.sh : draft render, three shots at once; safe to stop and start again
cd ~/w; venv/bin/python - 2>/dev/null <<'P' | grep '^S' | xargs -P3 -I{} sh -c 'venv/bin/python film/film.py draft --shot {} --threads 2 >> log/d_{}.log 2>&1 || echo {} >> log/fail.txt'
import bpy,sys; sys.path.insert(0,'film')
from shots import SHOTS
hold='S53 S57 S63'.split()
L=[s['id'] for s in SHOTS if s['set']!='card']
for i in [x for x in L if x not in hold]+hold: print(i)
P
