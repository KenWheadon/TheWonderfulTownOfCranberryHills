"""Where this film meets part 1's detective: his arms, the revolver, and what its bullets do."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import shrimp as SR_, spag as SG, den as D, food as FD, people as Q, noodle as ND, shots as SH
from motion import smooth as S, curve
V=Vector; CHEST=.165
def shrimp(shot): h=SR_.shrimp(); return h
def weight(d,t): a=d.get('aim'); return 0 if not a else S((t-a['t0'])/a['up'])*(1-S((t-a['t1'])/a['up']))
def kick(bangs,t): return sum(math.exp(-(t-b)*9)*min(1,(t-b)/.035) for b,_ in bangs if t>=b)
def arms(shot,d,kw,X):
    """left hand as the shot says; right hand hangs with the gun, or points it"""
    base=d.get('hands'); bangs=shot.get('bang',[]); down=SH.hands(R=SH.H([.24,.10,-.44],(.05,.30,-1),(-1,.15,0),62),L=SH.H([.25,.09,-.44],(.05,.25,-1),(-1,.1,0),26))
    def go(t,a):
        o=down(t,a)
        if base: o.update(base(t,a))
        w=weight(d,t)
        if w>0:
            M=a.world(t); P0=a.solve(t)[1]['Hips']-a.head['Hips']; sh=M@(a.head['RightArm']+V((P0.x,P0.y,0))); tg=d['aim']['p']; tg=V(tg(t) if callable(tg) else tg); k=kick(bangs,t); tg=tg+V((0,0,.55*k*min(1.,(tg-sh).length/1.2))); q=SR_.aim_hand(sh,tg,d['aim'].get('ext',.54)-.05*k); q['w']=1; r=o['Right']
            o['Right']={**{x:V(r[x]).lerp(V(q[x]),w) for x in('at','dir','palm','pole')},'grip':62,'w':1}
        return o
    kw['hands']=go; return kw
class Gun:
    def __init__(s,shot,a,bangs): s.a=a; s.o=SR_.revolver(); s.o.rotation_mode='QUATERNION'
    def m(s,t): return SR_.gun_matrix(s.a,t)
    def muzzle(s,t): return s.m(t)@SR_.MUZZLE
    def bake(s,fr,T,key,hide):
        for f in fr: key(s.o,s.m(T(f)),f)
# the three behind the table slump forward onto it, so everybody can see
WHERE=dict(d=(.0,-.60),b=(.58,-.64),g=(-.56,-.62),k=(-1.50,-.98),m=(.95,.52))
def size(w): return dict(R=.44,H=.34) if w in'mk' else dict(R=.31 if w!='g' else .33,H=.30,floor=.902,n=560)
def crown(w,at,top,A,t1,fr,T,key):
    """what lands on top of the pile"""
    if w=='g':
        import frogs as FR
        o=next((x for n,x in A['g'].p.parts.items() if n=='shades'),None) if 'g' in A else None
        if o is None: return
        me=o.data.copy(); c=sum((v.co for v in me.vertices),V())/len(me.vertices); me.transform(Matrix.Translation(-c)); q=Q.link(bpy.data.objects.new('lander',me)); up=.02; R=Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(-.35,4,'X')
    elif w=='b': q=D.katana(); ND.split_blade(q,-99,fr,T,lambda o,on,f:None); q.data.clear_geometry(); up=.10; R=Matrix.Rotation(.45,4,'Y')@Matrix.Rotation(math.pi,4,'X')
    elif w=='d': q=D.wallet(); up=.02; R=Matrix.Rotation(.9,4,'X')@Matrix.Rotation(.4,4,'Z')
    else: q=D.card(2); up=.03; R=Matrix.Rotation(.5,4,'X')
    q.rotation_mode='QUATERNION'
    for f in fr:
        u=T(f)-t1; h=max(0,.9-4.9*max(0,u)**2) if u<.43 else .05*abs(math.sin((u-.43)*13))*math.exp(-(u-.43)*8); key(q,Matrix.Translation((at[0],at[1]+.02,top-.045+up+h))@R,f); q.hide_render=u<0; q.keyframe_insert('hide_render',frame=f)
def spaghetti(shot,A,ST,fr,T,TICK,mode,key,hide):
    sc=bpy.context.scene; F=lambda t:round(t*24)+1
    for w,a in A.items():
        ts=a.d.get('spag')
        if ts is None: continue
        f0=F(ts); sc.frame_set(f0); bpy.context.view_layer.update(); L=[o for o in a.p.parts.values()]; at=WHERE[w]; z=size(w)
        s=SG.Spag(L,at,ts,seed=ord(w),**z); TICK.append(s); crown(w,at,s.top(),A,s.T1-.15,fr,T,key)
        for o in L:
            for f in fr: hide(o,T(f)<ts,f)
    for w in shot.get('piles',''):
        s=SG.Spag(None,WHERE[w],0,still=True,seed=ord(w),**size(w)); TICK.append(s); crown(w,WHERE[w],s.top(),A,-9,fr,T,key)
    if ST:
        ts=next(t for t,x in shot['bang'] if x=='stool'); bpy.context.view_layer.update(); L=[ST]+list(ST.children_recursive); s=SG.Spag(L,D.STOOL,ts,R=.36,H=.24,n=420,seed=8); TICK.append(s)
        for o in L:
            for f in fr: hide(o,T(f)<ts,f)
    h=A.get('h')
    if 'hatcard' in shot and h:
        o=D.card(3); o.rotation_mode='QUATERNION'; t0=shot['hatcard']
        for f in fr:
            t=T(f); W=h.world(t).to_3x3()@h.solve(t)[0]['Head']; q=max(0,t-t0); wob=.25*math.exp(-q*7)*math.sin(q*45); p=h.point('Head',h.p.crown+V((.045,-.095,.105)),t); key(o,Matrix.Translation(p)@W.to_4x4()@Matrix.Rotation(1.35+wob,4,'X')@Matrix.Rotation(.45,4,'Z'),f,1.25); hide(o,t>=t0,f)
    if 'openwal' in shot:
        import props as K; l=Q.mat('WalletL',(.13,.050,.020),.45,Coat_Weight=.25); t0=shot['openwal']; hv=[]
        for s_ in(-1,1): o=Q.prim('box',V((0,.045,0)),(.115,.088,.008),l,bevel=.004); o=K.join([o],'flap'); o.rotation_mode='QUATERNION'; hv.append((s_,o))
        def at(t):
            M=h.grip('Left',t); W=h.world(t).to_3x3(); return Matrix.Translation(M.translation+W@V((-.02,-.075,.030)))@W.to_4x4()@Matrix.Rotation(.0,4,'X')
        for f in fr:
            t=T(f); u=S((t-t0)/.3)
            for s_,o in hv: key(o,at(t)@Matrix.Rotation(math.pi/2-s_*(.10+1.0*u),4,'X'),f)
        TICK.append(ND.Purse(lambda t:at(t)@Matrix.Translation((0,-.03,.02)),t0+.12))
