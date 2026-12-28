"""tmg.py : when each line ends in its shot, and what is too close"""
import bpy,sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import SHOTS,TOTAL
W=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/words.json')); print(len(SHOTS),TOTAL)
for x in SHOTS:
    e=0
    for n,t in x.get('vo',[]):
        if t<e-.01: print(x['id'],n,'starts before the last line ends',t,e)
        e=t+W[n][-1][1]
    if e>x['s']-.2 : print(x['id'],'tail',round(x['s']-e,2))
