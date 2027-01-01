"""move_bps.py OUT CLIP : Shrimp Detective moving, for the Bass, Pike & Roe commercial. CLIP = read | evid | line. Writes OUT/CLIP.blend (the parts) and OUT/CLIP_PART.npy (frames, vertices, 3). He stands at the origin and faces -Y."""
import sys,os; _,OUT,CLIP=sys.argv; sys.argv=sys.argv[:1]; os.environ['FILM_VO']=os.path.expanduser('~/sole/vo_bps/')
import bpy, numpy as np, film as FI, bakelib as BL, lips
from shotkit import *
lips.TEXT['s1']=[(.16,1.42,'destroying evidence'),(1.50,2.46,'is a crime')]
FPS=24; BANG=3.55; AIM=(0,-1.3,1.50); DROP=2.12
hold=hands(**{q:H([.235,.33,.185],(-.25,.35,.9),(-1,.1,.1),46,pole=(.8,.1,-.8)) for q in 'LR'})
HE=lambda **k:P((0,0),0,**{**dict(blinks=[],lean=lambda t:(0,0),look=at_(0,-3.,1.55)),**k})
CAMK=dict(at=(0,-3,1.4),look=(0,0,1.2),lens=35,fstop=9,focus=(0,0,1.2))
def look(t):
    p=V((0,-.5,1.25)); q=V((.03*sin(t*3),-.5+.0,1.25)); up=smooth((t-.95)/.30); a=smooth((t-2.2)/.3)
    return q.lerp(V((0,-2.,1.62)),up).lerp(V(AIM)+V((0,-1,0)),a),1.
CL=dict(
 read=(3.1,HE(hands=hold,look=lambda t:(V((.05*sin(t*2.2),-.5,1.25+.02*sin(t*1.3))),1.),lean=lambda t:(.9*sin(t*1.7),0),blinks=[.8,2.1])),
 evid=(4.9,HE(look=look,lean=lambda t:(.9*sin(t*1.7)*(t<2),0),blinks=[1.55],gun=dict(to=AIM,up=2.34,dur=.34,shots=[BANG]),left=hands(L=hip))),
 line=(2.75,HE(look=lambda t:(V((0,-3.,1.55+.10*smooth((t-1.45)/.2)*(1-smooth((t-2.)/.3)))),1.),lean=lambda t:(1.2*sin(t*1.9),0),blinks=[.05,1.44],gun=dict(to=(0,-1.,.60),hold=1,shots=[]),left=hands(L=hip))))
G0=FI.gunner
def gunner(d):
    g=G0(d)
    if CLIP!='evid': return g
    def go(t,a):
        u=smooth((t-DROP)/.24); A,B=hold(t,a),g(t,a)
        if u<=0: return A
        if u>=1: return B
        o={}
        for q in B:
            o[q]=dict(B[q])
            for k in('at','dir','palm','pole'):
                if k in A[q] and k in B[q]: o[q][k]=V(A[q][k]).lerp(V(B[q][k]),u)
            for k in('grip','w'):
                if isinstance(A[q].get(k),(int,float)) and isinstance(B[q].get(k),(int,float)): o[q][k]=A[q][k]*(1-u)+B[q][k]*u
        return o
    return go
FI.gunner=gunner
import v3 as V3, shrimp as SH
F={}; h0=V3.hero; r0=SH.revolver
def mk(d_): F['h']=h0(d_); return F['h']
def rv(*a,**k): F['g']=r0(*a,**k); return F['g']
V3.MAKE['s']=mk; SH.revolver=rv
S=Film('shop'); sec,d=CL[CLIP]; n=round(sec*FPS); S(CLIP,sec,'','',hero=d,cam=CAMK,vo=[('s1',.10)] if CLIP=='line' else [])
R=FI.build(S.L[0],'board',None); h=F['h']; O=list(dict.fromkeys(list(h.parts.values())+list(h.rig.children_recursive)+([F['g']]+list(F['g'].children_recursive) if 'g' in F else [])))
R.go(1); bpy.context.view_layer.update(); BL.KEPT.clear(); N0=[o for o in O if not o.hide_render and o.type in('MESH','CURVE')]; BL.keep(CLIP,N0); BL.save(OUT,CLIP,{}); names=[o.name for o in BL.KEPT]; A={}
for f in range(1,n+1):
    R.go(f); dg=bpy.context.evaluated_depsgraph_get(); j=0
    for o in N0:
        e=o.evaluated_get(dg); me=e.to_mesh(); m=len(me.vertices)
        if not len(me.polygons): e.to_mesh_clear(); continue
        v=np.empty(m*3,np.float32); me.vertices.foreach_get('co',v); M=np.array(e.matrix_world,np.float32); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; nm=next(x for x in names if x==f'{CLIP}~{o.name}' or x.startswith(f'{CLIP}~{o.name}.')); A.setdefault(nm,[]).append(v); e.to_mesh_clear()
np.savez(f'{OUT}/{CLIP}.npz',**{k:np.stack(v).astype(np.float32) for k,v in A.items()}); print('DONE',CLIP,n,{k.split('~')[1][:10]:np.stack(v).shape[1] for k,v in A.items()},flush=True)
