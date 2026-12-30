"""the cut: (source shot, from, to) in that shot's own seconds. Every shot is used whole for now"""
import bpy  # noqa: shots needs mathutils, which comes with bpy
from shots import SHOTS
def e(c,s,a,b,**k): return dict(c=c,s=s,a=a,b=b,**k)
EDL=[e(s['id'],s['id'],0,s['s'],**({'title':s['title']} if 'title' in s else {})) for s in SHOTS]
START={}; t_=0
for x in EDL:
    x['f0']=round(x['a']*24); x['n']=round((x['b']-x['a'])*24); x['a']=x['f0']/24; x['len']=x['n']/24; START[x['c']]=t_/24; x['t']=t_/24; t_+=x['n']
TOTAL=t_/24
