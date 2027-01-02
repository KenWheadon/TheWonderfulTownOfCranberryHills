"""writes ../SCRIPT.md from the shot list: script.py OUT.md"""
import sys,re,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import bpy
from shots import SHOTS,TOTAL
o=['# Bear Trap, the script','',f'{len(SHOTS)} shots, {int(TOTAL//60)}:{round(TOTAL%60):02d} with the title. The numbers are the shots in [`shots_trap.py`](film/shots_trap.py).','']
for s in SHOTS:
    o+=[f"*({int(s['id'][1:])}) {s['what']}*",'']
    for q in re.split(r' (?=(?:GUY|DRY EYE EEL|SOUND|MUSIC):)',s['say']) if s['say'] else []:
        w,l=q.split(': ',1); o+=[f'*{w.capitalize()}: {l}*' if w in('SOUND','MUSIC') else f'**{w}:** {l}','']
open(sys.argv[1],'w').write('\n'.join(o).rstrip()+'\n')
