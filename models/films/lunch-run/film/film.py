"""film.py MODE [--shot S01,S02] [--at t,t] [--frames a-b] [--every n] [--res WxH] [--spp n] : draws LUNCH RUN. MODE: board | strip | final"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, time, argparse, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, lrset as LS, sets, town as TW, bike as BK, rider as RD, folk as FK, lips, cast as K, street as ST, ducks as DK
from motion import curve, smooth
V=Vector; pi=math.pi; FPS=24; S2=('Left','Right')
QUALITY=dict(board=((768,432),14),strip=((384,216),4),final=((768,432),6))
osc=lambda t,f,p=0.: math.sin(6.2832*f*t+p)
def bump(x,a=9,w=19): return 0 if x<=0 else 1.0-math.exp(-a*x)*math.cos(w*x)
def B(x,y,z=0.,roll=0.,pitch=0.,yaw=0.): return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(90+yaw),4,'Z')@Matrix.Rotation(math.radians(pitch),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')
def ride(x0,v,y,gear=.50,ang0=0.,sway=.8,k=0.,slow=1.):
    p=math.degrees(math.atan(k)); return lambda t:(B(x0+v*t,y,-k*(x0+v*t),roll=sway*math.sin(v*t/gear*slow),pitch=p),v*t,ang0+slow*v*t/gear)
def lerp(a,b,k): return Vector(a).lerp(Vector(b),k)
def mixhand(a,b,k):
    if k<=0: return a
    if k>=1: return b
    return dict(at=lerp(a['at'],b['at'],k),dir=lerp(a['dir'],b['dir'],k),palm=lerp(a['palm'],b['palm'],k),pole=lerp(a.get('pole',(0,0,-1)),b.get('pole',(0,0,-1)),k),grip=a.get('grip',30)*(1-k)+b.get('grip',30)*k)
def legs_pose(M,ang,**k):
    y,z=BK.SAD[0]; f={}
    for S in S2: sd=1 if S=='Left' else -1; a=ang+(pi if sd>0 else 0); f[S]=(BK.pedal(1,sd,ang)+V((-sd*.015,-.01,.012)),46+10*math.sin(a+.6),3)
    d=dict(M=M,hips=(0,y+.10,z+.045),pelvis=(0,0,2.2*math.sin(ang)),feet=f,knee=.34,pole=(0,-1,.5)); d.update(k); return d
def stand_pose(M,p,lean=0.,hands=None,spread=.10,**k):
    h=p.rig.data.bones['Hips'].head_local; b=p.rig.data.bones['LeftToeBase'].head_local; d=dict(M=M,hips=(0,h.y,h.z-p.ground-.012),spine=lean,feet={S:((sx*spread,b.y,0),0,9) for S,sx in(('Left',1),('Right',-1))},knee=.12,hands=hands or {}); d.update(k); return d
BA=((214,164,92),(112,56,22),(240,212,158),(186,104,42)); BB_=((222,178,108),(140,74,30),(246,222,172),(160,84,34))      # rugs the colour of toast
PZ=1.23; PY=.345           # how high and how far back his belly lies in the sandwich
def prone_pose(M,t,wig=1.,hands=True,reach=0.,**k):
    d=dict(M=M,hips=(0,PY,PZ),pelvis=(80,0,0),spine=-6,feet={S:((sx*.13,PY+.96+.03*osc(t,2.,sx),PZ-.02+.05*wig*osc(t,2.3,sx*1.4)),80+14*wig*osc(t,2.3,sx*1.4),12) for S,sx in(('Left',1),('Right',-1))},knee=.25,pole=(0,.1,-1))
    if hands: d['hands']={S:RD.grip_bar(M,0,S) for S in S2}
    d.update(k); return d
def mixpose(a,b,k,lift=0.):
    """from one body pose to another, both given in the same frame M"""
    q=lambda x,y:tuple(p+(r-p)*k for p,r in zip(x,y)); d=dict(a); d['hips']=tuple(lerp(a['hips'],b['hips'],k)+V((0,0,lift))); d['pelvis']=q(a.get('pelvis',(0,0,0)),b.get('pelvis',(0,0,0))); d['spine']=a.get('spine',0)*(1-k)+b.get('spine',0)*k; d['knee']=a.get('knee',.22)*(1-k)+b.get('knee',.22)*k; d['pole']=tuple(lerp(a.get('pole',(0,-1,.35)),b.get('pole',(0,-1,.35)),k)); d['feet']={S:(tuple(lerp(a['feet'][S][0],b['feet'][S][0],k)+V((0,0,lift*.8))),*q(a['feet'][S][1:],b['feet'][S][1:])) for S in S2}; d['head']=q(a.get('head',(0,0,0)),b.get('head',(0,0,0))); return d
def put(o,f,M,s=1.):
    l,q,_=M.decompose(); o.location=l; o.rotation_mode='QUATERNION'
    if o.get('lq'): p=Quaternion(o['lq']); q=-q if p.dot(q)<0 else q
    o['lq']=list(q); o.rotation_quaternion=q; o.scale=(s,)*3 if not isinstance(s,(tuple,Vector)) else s; [o.keyframe_insert(c,frame=f) for c in('location','rotation_quaternion','scale')]
def show(o,f,on):
    for x in [o]+list(o.children_recursive): x.hide_render=not on; x.keyframe_insert('hide_render',frame=f)
def face(h,fr,vo,who,keys,blinks=(),gain=1.35):
    for f in fr:
        t=(f-1)/FPS; v,loud=lips.mouth(vo,t,who); val={k:x*gain for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*gain*loud*(1-cl)); val['oo']=min(1.,val['oo']); val['blink']=min(1,max([0]+[1-abs(t-b)/.10 for b in blinks])*1.4)
        for k,c in keys.items(): k='wide' if k=='shock' and who in 'pv' else k; val[k]=min(2.,val.get(k,0)+curve(c,t)*(1.25 if k=='wide' else 1))
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
R_=lambda deg,ax:Matrix.Rotation(math.radians(deg),4,ax)
class Load:
    """what he has picked up: two rugs, the lid, the duck. stage: how it is stacked"""
    def __init__(s,S,rugs=True,lid=True,duck=True,long=False,ds=1.25):
        s.S=S; L=1.30 if long else .84; s.r=[TW.slab(L,.70 if long else .66,.055,BA,'toastA',7,.05 if long else .015),TW.slab(L,.72 if long else .64,.055,BB_,'toastB',3,.075 if long else .015)] if rugs else []
        s.lid=None
        if lid: a,b=LS.cover(); bpy.data.objects.remove(b); s.lid=base.empty('lid'); a.parent=s.lid
        s.d=DK.Duck('yellow',ds,own=True) if duck else None
    def pile(s,f,M,t,wob=0.,duckturn=0.,quack=0.,nod=0.,flap=None,skip=()):
        """loose on the back seat"""
        c=V((0,.66,.955)); 
        for i,(o,h) in enumerate(zip(s.r+[s.lid],(0,.058,.120))):
            if o is None or i in skip: continue
            a=wob*(1+i)*osc(t,1.55,-.5*i); put(o,f,M@Matrix.Translation(c+V((a*.022,.012*i,h)))@R_(a*2.4,'Y')@R_((-3,4,0)[i]+a*2,'Z'))
        a=wob*4*osc(t,1.55,-1.7)
        if s.d: s.d.pose(f,M@Matrix.Translation(c+V((a*.022,.02,.162)))@R_(a*2.2,'Y'),on='d' not in skip); s.d.face(f,quack=quack,turn=duckturn,nod=nod)
    def sandwich(s,f,M,t,open_=0.,turn=0.,quack=0.,nod=0.,bounce=1.):
        q=bounce*.010*osc(t,3.1); put(s.r[0],f,M@Matrix.Translation((0,.40,1.045))); put(s.r[1],f,M@Matrix.Translation((.0,.55+.015*osc(t,1.1),1.455+q+open_))@R_(1.5*osc(t,2.2),'X'))
        put(s.lid,f,M@Matrix.Translation((-.10,.78,1.405+q+open_*.8))@R_(3,'Y')); 
        if s.d: s.d.pose(f,M@Matrix.Translation((-.31,.44,1.045+q*.5))@R_(-72,'Z')@R_(6,'X')); s.d.face(f,quack=quack,turn=turn,nod=nod,tuck=.55)
# ================================================================ the shots
SHOTS=[]
def shot(id,s,title,text,board,vo=(),**k):
    def reg(fn): SHOTS.append(dict(id=id,s=s,title=title,text=text,board=list(board),vo=list(vo),fn=fn,**k)); return fn
    return reg
class Stage:
    def __init__(s,sh,mode,fr): s.sh=sh; s.mode=mode; s.fr=fr; s.vo=sh['vo']; s.who={}; s.light=mode!='final' or sh.get('light',False)
    def t(s): return [(f,(f-1)/FPS) for f in s.fr]
    def bike(s,fn,stand=False):
        s.b=fn; s.tb=BK.Tandem()
        for f,t in s.t(): M,d,a=fn(t); s.tb.key(f,M,d,a,stand)
    def pig(s,pose,keys={},blinks=(),name='p'):
        h=FK.pig(light=s.light); r=RD.Rider(h,pose); r.bake(s.fr); s.who['p']=r; face(h,s.fr,s.vo,'p',keys,blinks); s.p=h; return r
    def legs(s,extra=None):
        l=FK.pig_legs(); RD.Rider(l,lambda t:legs_pose(s.b(t)[0],s.b(t)[2],**(extra(t) if extra else {}))).bake(s.fr); return l
    def seat(s,t,h,**k): M,_,a=s.b(t); return RD.seat_pose(M,0,a,h,**k)
    def cam(s,at,look,lens=44,fstop=6.3,focus='p',shake=None,lin=False,fill=0): s.k=dict(at=at,look=look,lens=lens,fstop=fstop,focus=focus,shake=shake,lin=lin,fill=fill)
P1=[(.15,'p1')]
def seatfn(S,**kw):
    """riding on the front saddle; keyword values may be functions of time"""
    def go(t):
        h=S.p_; k={a:(b(t) if callable(b) else b) for a,b in kw.items()}; hd=k.pop('hand',None); d=S.seat(t,h,**k); M=d['M']
        for side,(target,w) in (hd or {}).items(): d['hands'][side]=mixhand(RD.grip_bar(M,0,side),target,w)
        return d
    return go
class LatePig:       # the pose functions need the person; the person is made inside Stage.pig
    pass
def pigride(S,keys={},blinks=(),gain=1.35,**kw):
    h=FK.pig(light=S.light); S.p_=S.p=h; r=RD.Rider(h,seatfn(S,**kw)); r.bake(S.fr); S.who['p']=r; face(h,S.fr,S.vo,'p',keys,blinks,gain); return r
# ---------------------------------------------------------------- 1
YB=-.6
@shot('S01',2.7,'Five miles to a sandwich','A country road. The pig man on his tandem finds a sign.',[1.7],music=1)
def s01(S):
    LS.sky(*S.q); sets.country(-6,18,signs=False); LS.billboard((9.,4.0,3.05),-22).scale=(1.45,)*3; S.bike(lambda t:(B(0,YB),0,.9),True)
    pigride(S,lean=12,look=lambda t:(V((9,4.4,2.9)),.9*smooth((t-.7)/.35)),keys=dict(smile=[[0,.2]],shock=[[.8,0],[1.1,1],[2.7,.8]]),blinks=[.55])
    S.cam([[0,(-3.9,-5.0,1.55)],[2.7,(-3.4,-4.6,1.55)]],[[0,(2.9,.9,1.95)],[2.7,(2.9,.9,1.95)]],31,9)
@shot('S02',3.15,'Today only!','He screams it.',[.9,2.3],vo=[('p1',.12)],close=1)
def s02(S):
    LS.sky(*S.q); sets.country(-14,8,signs=False,near=False); S.bike(lambda t:(B(0,YB,roll=.8*osc(t,6)*(t>.1)),0,.9),True)
    pigride(S,lean=lambda t:12+8*smooth((t-.05)/.2)+3*smooth((t-1.85)/.15),head=lambda t:(5*osc(t,.9),-6-5*smooth((t-.1)/.2)+2.0*osc(t,11)*smooth((t-.15)/.2)*(t<2.95),3*osc(t,1.3)),bounce=lambda t:.006*osc(t,7)*(.1<t<2.9),keys=dict(shock=[[0,.7],[.2,1.1],[3,1]],aa=[[.12,0],[.28,.75],[1.5,.6],[1.75,.1],[1.95,.1],[2.1,.75],[2.85,.6],[3.05,.15]]),blinks=[1.86],gain=1.8)
    S.cam([[0,(2.10,-1.75,1.60)],[.25,(1.78,-1.50,1.58)],[3.15,(1.55,-1.36,1.58)]],[[0,(.28,-.60,1.52)],[3.15,(.28,-.60,1.53)]],50,4.5,shake=[[.1,0],[.18,.012],[1.6,.010],[1.8,.004],[1.95,.012],[2.8,.010],[3.0,0]],fill=1)
# ---------------------------------------------------------------- 2
@shot('S03',2.9,'POP','Four legs. He takes off.',[.72,2.05],fxs=1)
def s03(S):
    LS.sky(*S.q); sets.country(-7,14,signs=False); v=lambda t:max(0,t-1.62); x=lambda t:2.9*v(t)**2 if t<2.6 else 2.9*.98**2+5.7*(t-2.6)
    slip=lambda t:0 if t<1.35 else 9*(t-1.35)**2+x(t)
    S.bike(lambda t:(B(x(t)-.10*smooth((t-1.35)/.2)*(t<1.62),YB,roll=curve([[0,0],[.3,1.2],[.45,0]],t)*osc(t,8)+1.5*osc(t,2.6)*smooth((t-1.6)/.2),pitch=curve([[1.5,0],[1.75,-13],[2.5,-7],[2.9,0]],t)),slip(t),2.3+slip(t)/.42),False)
    pigride(S,lean=lambda t:curve([[0,14],[.32,34],[.46,6],[.9,12],[1.5,24],[1.8,10],[2.2,22]],t),hipz=lambda t:.055+curve([[.2,0],[.34,.03],[.48,.09],[.9,0]],t),head=lambda t:(0,curve([[0,0],[.32,16],[.48,-10],[1.0,0]],t),0),keys=dict(strain=[[0,.6],[.32,1.1],[.42,0]],shock=[[.36,0],[.46,1.1],[1.1,.3]],smile=[[.9,0],[1.3,1]]),blinks=[1.15])
    y0,z0=BK.SAD[0]
    def kick(t,sx): return V((sx*(.20+.03*osc(t,1.9,sx)),y0+.82+.05*osc(t,2.3,sx),.62+.13*osc(t,2.4,sx*1.3)))
    for side,t0,tl,sx in(('Left',.36,1.10,1),('Right',.70,1.36,-1)):
        l=FK.pig_legs((side,))
        def pose(t,side=side,t0=t0,tl=tl,sx=sx):
            M,_,a=S.b(t); d=legs_pose(M,a); b_,p,o=d['feet'][side]; u=smooth((t-tl+.25)/.25); d['feet']={side:(kick(t,sx).lerp(b_,u) if u<1 else b_,(20+25*osc(t,2.4,sx))*(1-u)+p*u,6*(1-u)+o*u)}; d['grow']=bump(t-t0,11,24); d['pole']=(0,-1,.2+.3*u); return d
        RD.Rider(l,pose).bake(S.fr)
    TW.puffs(S.fr,FPS,lambda i,n:(1.42+.035*i,(-.83+x(1.42+.035*i),YB+random.Random(i).uniform(-.15,.15),.06)),34,3,size=.17,life=.6,drift=(-1.6,0,.2))
    S.cam([[0,(.55,-4.5,1.2)],[1.5,(.35,-4.2,1.15)],[1.75,(.45,-4.4,1.2)],[2.9,(1.6,-4.5,1.25)]],[[0,(.05,YB,1.10)],[1.6,(.05,YB,1.08)],[2.9,(3.4,YB,1.12)]],36,7,focus=4.2,shake=[[.35,0],[.40,.020],[.55,.003],[.69,.003],[.74,.020],[1.0,0]])
@shot('S04',2.5,'Woo-hoo-hoo!','Two seats, four legs, one pig.',[1.0],vo=[('p2',.35)],music=2)
def s04(S):
    LS.sky(*S.q); v=6.2; sets.country(-9,16,signs=False,near=False); S.bike(ride(-6,v,YB,.56)); S.legs()
    pigride(S,lean=16,bounce=lambda t:.012*math.sin(2*S.b(t)[2]),head=lambda t:(0,-9+4*osc(t,2.2),6*osc(t,1.1)),look=lambda t:(S.b(t)[0]@V((-2.2,-3.,1.7)),.35),keys=dict(smile=[[0,1]],shock=[[0,.6]]),blinks=[2.0],gain=1.7)
    S.cam(lambda t:(-6+v*t+2.3-.45*t,-4.2,1.05),lambda t:(-6+v*t+.1,YB,1.02),42,5.6)
# ---------------------------------------------------------------- 3  the clown
def bag_on(S,h,r,fr):
    return
@shot('S05',2.9,'Bread!','He yanks the rugs out from under the Cheeto Clown without stopping.',[1.0,1.45,2.5],vo=[('p3',.88)])
def s05(S):
    LS.sky(*S.q); TW.town(-22,8,0,['RUG EXCHANGE','SOLE MATES','CLOCKS','HATS AND LIDS'],near=False,mid=-1.2); v=5.4; yb=.35; t0=.98; xg=.62; S.bike(ride(xg-.45-v*t0,v,yb,.56)); S.legs()
    C0=V((0,1.42,0)); hand=lambda t:S.b(t)[0]@V((.78-.16*smooth((t-t0-.04)/.26),-.62+1.02*smooth((t-t0-.04)/.26),.58+.82*smooth((t-t0)/.26)))
    def lh(t):
        M=S.b(t)[0]; R=M.to_3x3(); return {'Left':(dict(at=hand(t)+V((-.05,0,.06)),dir=R@V((.6,-.3,-.75)),palm=R@V((-.6,-.3,-.6)),grip=64,pole=R@V((.7,.6,.2))),smooth((t-t0+.34)/.26))}
    pigride(S,lean=lambda t:curve([[t0-.35,16],[t0-.06,34],[t0+.3,18]],t),hand=lh,look=lambda t:(V((.6,1.2,.3)) if t<t0+.05 else S.b(t)[0]@V((-.6,-3.,1.5)),curve([[t0-.5,0],[t0-.25,.8],[t0+.02,.8],[t0+.12,0],[t0+.4,.5]],t)),keys=dict(shock=[[0,.3],[t0,.8]],smile=[[0,.6]]))
    TW.yanked((0,1.42),t0,lambda t:tuple(hand(t)),BA,'toastA',7,S.fr,FPS); TW.yanked((.03,1.44),t0,lambda t:tuple(hand(t)+V((-.03,.02,.02))),BB_,'toastB',3,S.fr,FPS,z0=.030,lag=.02)
    h=K.clown(True); S.c=h; g=t0+.10; W=lambda t:Matrix.Translation(C0+V((0,0,.045)))@R_(14,'Z'); hb=h.rig.data.bones['Hips'].head_local
    def cp(t):
        M=W(t); a=stand_pose(M,h,look=(S.b(t)[0]@V((0,-.3,1.5)),.85*(1-smooth((t-g-.25)/.12))),spread=.15); up=.20*math.sin(pi*max(0,min(1,(t-g)/.62))); k=max(0,min(1,(t-g-.60)/.20))**2; hop=.045*abs(math.sin(12*max(0,t-g-.80)))*math.exp(-5*max(0,t-g-.80))
        b=dict(a); z=.165-.045; b['hips']=(0,hb.y,z+hop); b['pelvis']=(-12,0,0); b['spine']=16; b['feet']={S_:((sx*.24,-.86,.10-.045+hop),-62,14) for S_,sx in(('Left',1),('Right',-1))}; b['knee']=.3; b['pole']=(0,-.4,1); d=mixpose(a,b,k,up*(1-k))
        if g<t<g+.62: u=t-g; d['feet']={S_:(V(d['feet'][S_][0])+V((0,.16*osc(u,5.2,sx*1.57),.05+.10*max(0,osc(u,5.2,sx*1.57+1.5))))*smooth(u/.12)*(1-k),25*osc(u,5.2,sx*1.57)*(1-k)-62*k,10) for S_,sx in(('Left',1),('Right',-1))}
        nod=22*smooth((t-g-.18)/.12)*(1-smooth((t-g-.62)/.12)); d['head']=(0,nod,0); d['look']=a['look'] if t<g+.3 else (V((4,-2.6,1.2)),.9*smooth((t-g-.95)/.2)); R=M.to_3x3(); up_=smooth((t-g)/.15)*(1-smooth((t-g-.72)/.12)); hz=d['hips'][2]
        bl=V((.30,hb.y-.24,hz+.18)); br=V((-.34,hb.y-.10,hz-.02+.05*k)); d['hands']={'Left':dict(at=M@(bl+V((.10*up_,0,.42*up_))),dir=R@V((-.5,-.75,.2)),palm=R@V((-.45,-.1,-.85)),grip=34,pole=R@V((.7,.4,-.6))),'Right':dict(at=M@(br+V((-.12*up_,-.05,.62*up_))),dir=R@V((-.2,-.4,-.9+1.7*up_)),palm=R@V((.6,-.6,.1)),grip=20,pole=R@V((-.8,.4,-.4)))}; return d
    r=RD.Rider(h,cp); r.bake(S.fr); S.who['c']=r; face(h,S.fr,(),'c',dict(shock=[[t0-.4,0],[t0,.5],[g+.2,.9],[2.0,.3]],sad=[[g+.9,0],[g+1.2,1]]),[.5,2.45],1.2)
    bag=base.link(bpy.data.objects.new('bag',ST.bag_mesh()))
    for f,t in S.t(): G=r.grip('Left',t); d=cp(t); put(bag,f,Matrix.Translation(G.translation+W(t).to_3x3()@V((-.10,-.05,.06)))@R_(14,'Z')@R_(-10,'X'),1.15)
    rn=random.Random(4); ps=[ST.puff_mesh(i) for i in range(5)]
    for i in range(16):
        o=base.link(bpy.data.objects.new('cheeto',ps[i%5])); p0=C0+V((.25,-.25,1.35)); vel=V((rn.gauss(.1,.7),rn.gauss(-.3,.6),rn.uniform(1.4,3.4))); sp=rn.uniform(-14,14); ax=V((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1))).normalized()
        for f,t in S.t(): u=max(0,t-g-.02); q=p0+vel*u-V((0,0,4.9*u*u)); q.z=max(.02,q.z); put(o,f,Matrix.Translation(q)@Matrix.Rotation(sp*min(u,1.1),4,ax),1.9 if u>0 else 1e-4)
    TW.puffs(S.fr,FPS,lambda i,n:(g+.78+.004*i,(random.Random(i).uniform(-.3,.3),1.35+random.Random(i+9).uniform(-.25,.25),.05)),12,5,size=.20,life=.5)
    S.cam([[0,(2.75,-2.75,1.28)],[2.9,(2.60,-2.55,1.22)]],[[0,(-.35,1.35,1.02)],[1.5,(-.05,1.38,1.0)],[2.9,(0,1.4,.72)]],38,8,focus=4.9,shake=[[g+.76,0],[g+.80,.018],[g+1.1,0]])
# ---------------------------------------------------------------- 3b  the manhole man
@shot('S07',2.5,'Bread!','He takes the lid clean off the Manhole Man.',[.75,1.15,2.1],vo=[('p4',.62)])
def s07(S):
    LS.sky(*S.q); TW.town(-16,16,0,['HATS AND LIDS','CLOCKS','DUCK LAUNDRY','BUTTONS'],near=False,mid=.6); v=5.4; yb=-.35; t0=.92; HP=V((0,-1.30,0)); S.bike(ride(-.10-v*t0,v,yb,.56)); S.legs()
    h=K.Snake(); S.m=h; h.frame.location=(HP.x,HP.y,.006); dk=base.mat('Shaft',(.012,.011,.010),1.); base.mesh('hole',[(HP.x,HP.y,.004)]+[(HP.x+.335*math.cos(a*pi/24),HP.y+.335*math.sin(a*pi/24),.004) for a in range(48)],[(0,1+i,1+(i+1)%48) for i in range(48)],dk,False)
    g=h.ground; F=V((.42,-.90,0)).normalized(); cz=lambda t:.42+.05*bump(t-t0-.02,5,13)+.012*osc(t,.6); cache={}
    def sw(t):
        k=round(t*1000)
        if k not in cache: z=cz(t); a=.05*osc(max(0,t-t0),2.1)*math.exp(-3*max(0,t-t0))*(t>t0); cache[k]=h.sweep([(HP.x,HP.y,-3.0),(HP.x,HP.y,-1.4),(HP.x,HP.y,-.4),(HP.x+a,HP.y,z)],F)
        return cache[k]
    def mp(t):
        M=Matrix(sw(t)[1])@Matrix.Translation((0,0,g)); R=M.to_3x3(); d=stand_pose(M,h); k=smooth((t-t0-.42)/.28); hz=h.rig.data.bones['Head'].head_local.z-g+.16; hy=h.rig.data.bones['Head'].head_local.y; pat=.03*max(0,osc(t,3.2)); d['head']=(0,-3+0*t,0)
        d['look']=(S.b(t)[0]@V((0,-.2,1.5)),.0 if t<t0 else .8*smooth((t-t0-.10)/.16)*(1-smooth((t-t0-1.0)/.2)))
        d['hands']={S_:dict(at=M@V((sx*.13,hy-.02,hz+.05+pat)),dir=R@V((-sx*.85,.0,.25)),palm=R@V((-sx*.2,0,-1)),grip=8,w=k,pole=R@V((sx*1,-.25,.2))) for S_,sx in(('Left',1),('Right',-1))}; return d
    r=RD.Rider(h,mp); r.bake(S.fr); S.who['m']=r; ST.baked(h.tube,S.fr,lambda f:sw((f-1)/FPS)[0]); face(h,S.fr,(),'m',dict(shock=[[t0-.1,0],[t0+.05,1],[1.7,.7]],sad=[[1.6,0],[2.0,1]]),[.4,1.75],1.1)
    lid=h.parts['lid']; ltop=lambda t:r.point('Head',h.rig.data.bones['Head'].head_local+V((0,-.02,h.lid_top-h.rig.data.bones['Head'].head_local.z-.02)),t)
    for f,t in S.t(): show(lid,f,t<t0)
    P0=ltop(t0); hw=lambda t:lerp(P0+V((0,-.02,.03)),S.b(t)[0]@V((-.62,-.30,1.42)),smooth((t-t0)/.22)) if t>=t0 else lerp(S.b(t)[0]@V((-.72,-.55,1.12)),P0+V((0,0,.03)),smooth((t-t0+.12)/.12))
    def rh(t): R=S.b(t)[0].to_3x3(); return {'Right':(dict(at=hw(t)-(R@V((-.30,-.35,-.10))).normalized()*.10+V((0,0,.02)),dir=R@V((-.6,-.7,-.12)),palm=R@V((.1,.0,-1)),grip=40,pole=R@V((-.6,.5,-.4))),smooth((t-t0+.40)/.24))}
    pigride(S,lean=lambda t:curve([[t0-.35,16],[t0-.05,27],[t0+.3,14]],t),hand=rh,look=lambda t:(P0,.8*(1-smooth((t-t0)/.12)) if t>t0-.4 else 0),keys=dict(shock=[[0,.3],[t0,.7]],smile=[[0,.6]]))
    a,b=LS.cover(); bpy.data.objects.remove(b); e=base.empty('flying'); a.parent=e
    for f,t in S.t():
        k=smooth((t-t0)/.25); M=S.b(t)[0]; put(e,f,Matrix.Translation(hw(t)+V((-.0,0,-.05))-(M.to_3x3()@V((.0,.0,0))))@R_(-28*k,'X')@R_(40*osc(t,1.)*k,'Z')); show(e,f,t>=t0)
    S.cam([[0,(1.75,-4.7,1.12)],[2.5,(1.45,-4.2,1.10)]],[[0,(-.05,-1.0,.86)],[1.2,(-.02,-1.1,.76)],[2.5,(0,-1.25,.66)]],42,6.3,focus='m',shake=[[t0-.02,0],[t0+.03,.012],[t0+.3,0]])
# ---------------------------------------------------------------- 3c  the duck
YH=-4.15
@shot('S08',2.3,'Mustard!','He snatches a duck.',[.55,1.5],vo=[('p5',.72)])
def s08(S):
    LS.sky(*S.q); v=5.6; t0=.86; x0=-4; xh=x0+v*t0-.15; TW.town(-16,18,0,['CLOCKS','SOLE MATES','BUTTONS','SOUP'],near=False,mid=2); yb=-3.35; S.bike(ride(x0,v,yb,.56)); S.legs()
    hy=LS.hydrant()[0]; hy.location=(xh,YH,.02); base.boxes([((xh-.4,YH-.4,0),(xh+.4,YH+.35,.03),0)],[base.mat('Pad',(.5,.48,.44),.9)],'pad')
    D=DK.Duck('yellow',1.25,own=True); P0=V((xh,YH,.80)); grab=lambda t:P0+V((0,0,.20)) if t<t0 else lerp(P0+V((0,0,.20)),S.b(t)[0]@V((-.62,-.66,1.52+.02*osc(t,3))),smooth((t-t0)/.30))
    def rh(t): R=S.b(t)[0].to_3x3(); p=grab(t) if t>=t0 else lerp(S.b(t)[0]@V((-.66,-.55,1.15)),grab(t),smooth((t-t0+.12)/.12)); q=smooth((t-t0)/.3); return {'Right':(dict(at=p+R@V((.02,.10,-.16*q+.02)),dir=lerp(R@V((-.5,-.8,-.1)),R@V((0,-.25,1)),q),palm=lerp(R@V((-.6,.2,-.3)),R@V((-.1,-1,-.2)),q),grip=46,pole=R@V((-.7,.6,-.3))),smooth((t-t0+.40)/.24))}
    pigride(S,lean=lambda t:curve([[t0-.35,16],[t0-.05,26],[t0+.3,13]],t),hand=rh,look=lambda t:(grab(t),.8 if t>t0-.4 else 0),keys=dict(shock=[[0,.3],[t0,.6]],smile=[[0,.8]]),blinks=[2.0])
    for f,t in S.t():
        q=smooth((t-t0)/.3); D.pose(f,Matrix.Translation(grab(t)-V((0,0,.24))+V((.24*q,0,.02*q)))@R_(90-60*(1-q)-25*q+8*osc(t,4)*q,'Z')@R_(12*osc(t,5)*q,'Y')); D.face(f,quack=.9*max(0,osc(t,3.3))*(t0<t<t0+.35),turn=.35*osc(t,.5)*(1-q),nod=-.3*q)
    S.cam(lambda t:(x0+v*t+1.9-.55*t,-7.6,1.35),lambda t:(x0+v*t+.25,-3.6,1.12),42,5.6)
@shot('S09',2.6,'It all piles up','Rugs, lid, duck. The bike wobbles.',[1.2],music=2)
def s09(S):
    LS.sky(*S.q); v=5.0; x0=-6; TW.town(-22,14,0,['SOUP','PIANO LESSONS','DUCK LAUNDRY','GOOD FENCES'],near=False,mid=0); w=lambda t:smooth(t/.5); S.bike(lambda t:(B(x0+v*t,-.6+.16*osc(t,1.2)*w(t),roll=12.5*osc(t,1.2)*w(t),yaw=8*osc(t,1.2,1.2)*w(t)),v*t,v*t/.56)); S.legs()
    pigride(S,lean=lambda t:16+4*osc(t,1.2),head=lambda t:(8*osc(t,1.2,.6),-2,-7*osc(t,1.2)),look=lambda t:(S.b(t)[0]@V((-.5,.7,1.4)),.55*smooth((t-.9)/.25)*(1-smooth((t-1.9)/.2))),keys=dict(smile=[[0,.9],[.9,.2],[2,.6]],shock=[[.5,.1],[1,.9],[2,.3]]),blinks=[1.95])
    L=Load(S)
    for f,t in S.t(): L.pile(f,S.b(t)[0]@R_(-5*osc(t,1.2,-.5)*w(t),'Y'),t,2.3*w(t),duckturn=.5*osc(t,.8),quack=.8*(1.33<t<1.62))
    S.cam(lambda t:(x0+v*t+2.6-.45*t,-4.75,1.25),lambda t:(x0+v*t-.12,-.6,1.02),43,6)
# ---------------------------------------------------------------- 4
@shot('S10',2.35,'The duck has a question','At full speed.',[1.2],vo=[('d1',.75)],close=1)
def s10(S):
    LS.sky(*S.q); v=5.4; x0=-6; TW.town(-22,14,0,['BUTTONS','CLOCKS','SOLE MATES','GOOD FENCES'],near=False,mid=0); S.bike(ride(x0,v,-.6,.56,sway=1.6)); S.legs(); pigride(S,lean=15)
    L=Load(S); q=DK.talk([('d1',.75)],'d',1.15)
    for f,t in S.t(): L.pile(f,S.b(t)[0],t,.35,duckturn=curve([[0,0],[.35,0],[.6,-1.05],[2.35,-1.05]],t)+.05*osc(t,3),quack=q(t),nod=.12*osc(t,1.7)+.25*q(t))
    S.cam(lambda t:(x0+v*t-.62+.10*t,-2.35,1.40),lambda t:(x0+v*t-.52,-.6,1.36),50,5,focus=1.75,fill=1)
# ---------------------------------------------------------------- 5
@shot('S11',2.3,'He looks at the duck. He looks at himself.','Oh no.',[.75,1.75],close=1)
def s11(S):
    LS.sky(*S.q); v=5.2; x0=-6; TW.town(-22,14,0,['CLOCKS','HATS AND LIDS','SOUP','GOOD FENCES'],near=False,mid=0); S.bike(ride(x0,v,-.6,.56)); S.legs()
    pigride(S,lean=lambda t:13-3*smooth((t-1.2)/.3),look=lambda t:(S.b(t)[0]@(V((-.50,.62,1.42)).lerp(V((-.12,-.42,.95)),smooth((t-1.15)/.28))),curve([[.1,0],[.42,.95],[1.1,.95],[1.45,1],[2.3,1]],t)),keys=dict(shock=[[0,.2],[.5,.4],[1.5,.3],[1.8,1.0]]),blinks=[1.2,2.0])
    L=Load(S)
    for f,t in S.t(): L.pile(f,S.b(t)[0],t,.3,duckturn=-.25)
    S.cam(lambda t:(x0+v*t+2.15,-2.35,1.62),lambda t:(x0+v*t-.02,-.62,1.34),46,5,fill=1)
@shot('S12',1.15,'Screech','Brakes.',[.6],fxs=1)
def s12(S):
    LS.sky(*S.q); x0=-3.2; v=5.2; s=1.15; X=lambda t:x0+v*t-.5*v*t*t/1.1 if t<1.1 else x0+v*.55; TW.town(-12,8,0,['HATS AND LIDS','SOLE MATES','BUTTONS'],near=False,mid=0); S.bike(lambda t:(B(X(t),-.6,yaw=curve([[0,0],[.3,-7],[1.1,-13]],t),roll=curve([[0,0],[.5,5],[1.1,0]],t)),.35*t,2.2)); S.legs(); pigride(S,lean=lambda t:curve([[0,12],[.3,2],[1.0,4]],t)); L=Load(S)
    for f,t in S.t(): L.pile(f,S.b(t)[0],t,.5)
    TW.puffs(S.fr,FPS,lambda i,n:(.02+.0135*i,(X(.02+.0135*i)+(-.83 if i%3 else .99),-.6+random.Random(i).uniform(-.1,.1),.05)),70,6,col=(.78,.76,.74),size=.13,life=.5,drift=(.8,0,.2))
    S.cam(lambda t:(X(t)*.7+1.0,-3.0,.42),lambda t:(X(t)*.85-.35,-.6,.46),36,6.3,focus='look',shake=[[0,.010],[.9,.008],[1.1,0]])
@shot('S13',3.35,"I'm the ham!",'It all makes sense.',[.75,2.35],vo=[('p6',.18),('p7',1.62)],close=1)
def s13(S):
    LS.sky(*S.q); TW.town(-14,8,0,['HATS AND LIDS','SOLE MATES','BUTTONS'],near=False,mid=0); S.bike(lambda t:(B(-.35,-.6,yaw=-13),0,2.2)); S.legs()
    pigride(S,lean=lambda t:curve([[0,12],[.35,5],[1.45,8],[1.75,2],[2.4,-1]],t),head=lambda t:(0,curve([[0,8],[.4,-12],[1.3,-8],[1.7,0],[2.3,-6]],t),curve([[0,0],[.5,4],[1.6,-3],[2.6,3]],t)),look=lambda t:(V((1.9,-2.6,1.6)),curve([[0,0],[.5,.7]],t)),hand=lambda t:{'Right':(lambda M,R:(dict(at=M@V((-.13,-.40,1.30)),dir=R@V((.75,.35,.45)),palm=R@V((.3,.95,-.1)),grip=16,pole=R@V((-.9,-.1,-.6))),smooth((t-1.55)/.25)))(S.b(t)[0],S.b(t)[0].to_3x3())},keys=dict(shock=[[0,.6],[.3,1.1],[1.4,.8],[2.2,.6]],smile=[[1.4,0],[1.9,.6],[2.9,1.1]]),blinks=[1.48,3.0])
    L=Load(S)
    for f,t in S.t(): L.pile(f,S.b(t)[0],t,.0,duckturn=-.55*smooth((t-1.4)/.2),nod=.4*smooth((t-2.95)/.15)*(1-smooth((t-3.15)/.15)))
    S.cam([[0,(1.45,-2.55,1.62)],[.4,(1.30,-2.35,1.60)],[3.35,(1.05,-2.12,1.60)]],[[0,(-.14,-.62,1.46)],[3.35,(-.16,-.62,1.48)]],50,5,fill=1)
# ---------------------------------------------------------------- 6
def roll_on(x0,y,k=0.,v0=.2,a=1.2): return lambda t:(lambda s:(B(x0+s,y,-k*(x0+s),pitch=math.degrees(math.atan(k)),roll=1.2*osc(t,1.2)),s,2.2+s/.45+4.0*t))(v0*t+.5*a*t*t)
@shot('S14',2.3,'In he goes','He dives between the rugs. His back legs keep pedaling.',[.62,1.15,2.0],fxs=1)
def s14(S):
    LS.sky(*S.q); TW.town(-14,10,0,['HATS AND LIDS','SOLE MATES','BUTTONS'],near=False,mid=0); S.bike(roll_on(-.6,-.6,0,.1,1.1)); S.legs(); tl=1.22; h=FK.pig(light=S.light); S.p_=S.p=h
    def pose(t):
        M,_,a=S.b(t); A=RD.seat_pose(M,0,a,h,lean=curve([[0,8],[.34,30],[.5,0]],t)); P=prone_pose(M,t,wig=smooth((t-tl)/.2)); k=smooth((t-.42)/(tl-.42)); d=mixpose(A,P,k,.78*math.sin(pi*max(0,min(1,(t-.38)/(tl-.38))))**1.0*(1 if t<tl else 0)); hw=1-smooth((t-.40)/.1)*(1-smooth((t-tl)/.25)); R=M.to_3x3(); hp=V(d['hips'])
        up={S_:dict(at=M@(hp+V((sx*.34,-.50,.55))),dir=R@V((sx*.3,-.8,.6)),palm=R@V((0,-.5,-1)),grip=10,pole=R@V((sx*1,0,-.4))) for S_,sx in(('Left',1),('Right',-1))}; d['hands']={S_:mixhand(up[S_],RD.grip_bar(M,0,S_),hw) for S_ in S2}; d['head']=(0,-8*k,0); return d
    r=RD.Rider(h,pose); r.bake(S.fr); S.who['p']=r; face(h,S.fr,(),'p',dict(smile=[[0,.9]],shock=[[.3,.2],[.5,1],[1.6,.6]],aa=[[.35,0],[.5,.5],[1.2,.5],[1.5,.1]]),[tl+.04])
    L=Load(S,long=True)
    for f,t in S.t():
        M=S.b(t)[0]; k=smooth((t-.30)/.35); fly=math.sin(pi*max(0,min(1,(t-.34)/(tl-.34)))); q=smooth((t-tl)/.10); sq=.05*math.exp(-9*max(0,t-tl))*math.cos(20*max(0,t-tl))*(t>=tl); s=.65+.35*k
        put(L.r[0],f,M@Matrix.Translation(lerp((0,.66,.955),(0,.40,1.045),k)),(1,s,1)); hi=lerp((0,.66,1.013),(0,.55,1.455),k)+V((0,.25*fly,1.55*fly-sq)); put(L.r[1],f,M@Matrix.Translation(hi)@R_(-26*fly,'X')@R_(10*fly*osc(t,2),'Y'),(1,s,1))
        put(L.lid,f,M@Matrix.Translation(lerp((0,.68,1.075),(-.10,.78,1.405),k)+V((-.05*fly,.30*fly,1.25*fly-sq)))@R_(200*fly*0+55*fly,'X')); dk=lerp((0,.68,1.117),(-.31,.44,1.045),k)+V((-.25*fly,.1*fly,.95*fly)); L.d.pose(f,M@Matrix.Translation(dk)@R_(-72*k,'Z')@R_(25*fly,'X')); L.d.face(f,quack=.9*max(0,osc(t,3))*(.35<t<tl),turn=0,nod=-.3*fly,tuck=.55*q)
    TW.puffs(S.fr,FPS,lambda i,n:(tl+.003*i,(S.b(tl)[0]@V(((-1)**i*.36,random.Random(i).uniform(-.2,1.0),1.25)))),18,8,size=.15,life=.5,rise=.5)
    S.cam(lambda t:(1.25+S.b(t)[0].translation.x*.8,-5.3,1.5),lambda t:tuple(V((S.b(t)[0].translation.x-.05,-.6,curve([[0,1.3],[.7,1.62],[1.25,1.35],[2.3,1.22]],t)))),37,7,focus='p',shake=[[tl-.02,0],[tl+.03,.02],[tl+.35,0]])
KH=.17
@shot('S15',2.9,'Pig sandwich, downhill','Through the middle of town.',[1.3],music=3)
def s15(S):
    LS.sky(*S.q); v=8.6; x0=-10; TW.town(-28,24,KH,['SANDWICHES','DUCK LAUNDRY','CLOCKS','PIANO LESSONS','SOUP'],near=False,mid=6); S.bike(ride(x0,v,-.6,.62,k=KH,sway=1.0)); S.legs(); h=FK.pig(light=S.light); S.p=h
    r=RD.Rider(h,lambda t:prone_pose(S.b(t)[0],t,head=(0,-8+3*osc(t,2.4),4*osc(t,1.2)))); r.bake(S.fr); S.who['p']=r; face(h,S.fr,(),'p',dict(smile=[[0,1]],shock=[[0,.7]],aa=[[0,.45]]),[1.7]); L=Load(S,long=True)
    for f,t in S.t(): L.sandwich(f,S.b(t)[0],t,turn=.2*osc(t,1),nod=-.2)
    S.cam(lambda t:(x0+v*t+1.15-.5*t,-5.6,1.0-KH*(x0+v*t+1.15-.5*t)),lambda t:(x0+v*t+.05,-.6,1.02-KH*(x0+v*t+.05)),40,7)
@shot('S16',2.9,'Past the sandwich shop','Nobody can stop him now, him included.',[.9,1.9],music=3,skip=17)
def s16(S):
    LS.sky(*S.q,sun=V((.80,-.26,.54)).normalized()); v=9.; x0=-19; k=KH; TW.town(-60,10,k,['SANDWICHES','CLOCKS','SOLE MATES','DUCK LAUNDRY','SOUP'],near=True,mid=-6.5); S.bike(ride(x0,v,-.9,.62,k=k,sway=1.0)); S.legs(); h=FK.pig(light=S.light); S.p=h
    r=RD.Rider(h,lambda t:prone_pose(S.b(t)[0],t,head=(0,-8+3*osc(t,2.4),4*osc(t,1.2)))); r.bake(S.fr); S.who['p']=r; face(h,S.fr,(),'p',dict(smile=[[0,.9]],shock=[[0,.9]],aa=[[0,.5]]),[1.5]); L=Load(S,long=True)
    for f,t in S.t(): L.sandwich(f,S.b(t)[0],t,nod=-.2)
    g=FK.granny(); bx=(-5.4,2.75); W=Matrix.Translation((bx[0],bx[1],-k*bx[0]+.13))@R_(20,'Z'); pt=lambda t:S.b(t)[0]@V((0,-.3,1.3)); rg=RD.Rider(g,lambda t:stand_pose(W,g,look=(pt(t),.9))); rg.bake(S.fr); face(g,S.fr,(),'g',dict(shock=[[.4,0],[.9,1]]),[.5,2.2]); b=FK.gymbro(); W2=Matrix.Translation((bx[0]+1.15,bx[1]+.1,-k*(bx[0]+1.15)+.13))@R_(-8,'Z'); rb=RD.Rider(b,lambda t:stand_pose(W2,b,look=(pt(t),.9),spread=.13)); rb.bake(S.fr); face(b,S.fr,(),'b',dict(shock=[[.6,0],[1.1,.9]]),[.9],1.1)
    S.cam([[0,(1.9,-2.7,-k*1.9+.85)],[2.9,(1.9,-2.6,-k*1.9+.85)]],lambda t:(lambda q:(q.x*.55-3.2,q.y*.5,q.z*.55+.15*0-(-3.2)*k*.45+.62))(S.b(t)[0]@V((0,0,.9))),36,8,focus='p')
# ---------------------------------------------------------------- 7
def coast(x0=-3,v=2.6): return lambda t:(B(x0+v*t,-.6,roll=1.0*osc(t,1.0)),v*t,v*t/.42)
FLAT=['PIANO LESSONS','BUTTONS','CLOCKS','GOOD FENCES','SOUP']
def close_sandwich(S,x0=-3,v=2.6):
    LS.sky(*S.q); TW.town(-16,14,0,FLAT,near=False,mid=0); S.bike(coast(x0,v)); S.legs(); h=FK.pig(light=S.light); S.p=S.p_=h; return h
@shot('S17',2.6,"He can't eat it",'He is in it.',[.7,1.7],close=1)
def s17(S):
    h=close_sandwich(S); bite=lambda t:max(0,osc(t,1.55,-1.2))**.7
    def pose(t): k=bite(t); up=smooth((t-1.42)/.2); return prone_pose(S.b(t)[0],t,.7,spine=-6+10*k*(1-up)-8*k*up,head=(18*osc(t,.75),34*k*(1-up)-40*k*up,8*osc(t,1.55)))
    r=RD.Rider(h,pose); r.bake(S.fr); S.who['p']=r; face(h,S.fr,(),'p',dict(strain=[[0,.3],[2.6,.7]],aa=[[i*.05,(.85*bite(i*.05)*(1 if osc(i*.05,5)>-.3 else .2))] for i in range(53)]),[1.4]); L=Load(S,long=True)
    for f,t in S.t(): L.sandwich(f,S.b(t)[0],t,turn=.6,nod=.1)
    S.cam(lambda t:(-3+2.6*t+2.05,-2.45,1.52),lambda t:(-3+2.6*t+.34,-.66,1.27),44,5,fill=1)
def head2(S,t0,look,vo,keys,blinks=(),nodfn=None,P=(-.29,-.17,1.46)):
    """a second pig head on a springy neck"""
    h=FK.pig_head(light=S.light); hb=h.rig.data.bones; nk=hb['Neck'].head_local; hd=hb['Head'].head_local; g=h.ground; st=lambda t:bump(t-t0,6.5,20)
    root=lambda t:S.b(t)[0]@V(P)
    def pose(t): M=S.b(t)[0]; w=.10*math.exp(-3.2*max(0,t-t0))*osc(max(0,t-t0),2.6); up=.085*st(t); d=stand_pose(M,h); H=hb['Hips'].head_local; d['hips']=tuple(V(P)+V((w,0,up))-(nk-V((0,0,g)))+(H-V((0,0,g)))); d['head']=(0,(nodfn(t) if nodfn else 0),120*w); d['look']=look(t); return d
    r=RD.Rider(h,pose); r.bake(S.fr); 
    for f,t in S.t():
        k=max(.001,min(1.25,bump(t-t0,8,22))) if t>t0 else .001; c=root(t)-V((0,0,.02)); L=r.world(t).translation; h.rig.location=c+(L-c)*k; h.rig.scale=(k,)*3; h.rig.keyframe_insert('location',frame=f); h.rig.keyframe_insert('scale',frame=f)
        for o in h.parts.values(): o.hide_render=t<=t0; o.keyframe_insert('hide_render',frame=f)
    face(h,S.fr,vo,'v',keys,blinks); S.who['v']=r
    sk=h.parts['body'].data.materials[0]; tb=FK.neck_tube(h)      # a stretchy neck down into the bread
    for f,t in S.t():
        a=root(t)+S.b(t)[0].to_3x3()@V((0,.06,-.13)); b=r.point('Neck',nk+V((0,.004,.075)),t); d=b-a; k=max(.02,min(1.,bump(t-t0,8,22)))*(t>t0)+1e-3; q=d.to_track_quat('Z','Y').to_matrix().to_4x4(); put(tb,f,Matrix.Translation(a)@q,(k,k,d.length*min(1,k))); show(tb,f,t>t0)
    return r
def prone_pig(S,h,keys,blinks=(),**kw):
    def pose(t):
        k={a:(b(t) if callable(b) else b) for a,b in kw.items()}; hd=k.pop('hand',None); d=prone_pose(S.b(t)[0],t,.6,**k)
        for side,(target,w) in (hd or {}).items(): d['hands'][side]=mixhand(d['hands'][side],target,w)
        return d
    r=RD.Rider(h,pose); r.bake(S.fr); S.who['p']=r; face(h,S.fr,S.vo,'p',keys,blinks); return r
HX=(-.60,-.62)
@shot('S18',2.9,'POP again','A second head.',[1.0,2.1],vo=[('p8',.12)],close=1,fxs=1)
def s18(S):
    h=close_sandwich(S); t0=1.42; prone_pig(S,h,dict(strain=[[0,.6],[.3,1.2],[1.38,1.4],[1.5,0]],shock=[[1.4,0],[1.55,1.1],[2.9,.7]],smile=[[2.0,0],[2.5,.8]]),[1.44,2.3],head=lambda t:(0,curve([[0,8],[.4,16],[1.35,24],[1.5,-14],[2.0,0]],t)+1.5*osc(t,11)*(t<1.4),1.2*osc(t,13)*(t<1.4)),look=lambda t:(S.b(t)[0]@V((-.30,-.45,1.72)),.85*smooth((t-1.85)/.2)))
    head2(S,t0,lambda t:(S.b(t)[0]@V((-2.2,-2.4,1.6)),.5),(),dict(shock=[[1.4,1],[1.9,.4],[2.4,.1]]),[1.75,2.6]); L=Load(S,long=True)
    for f,t in S.t(): L.sandwich(f,S.b(t)[0],t,open_=.03*bump(t-t0,6,20)*math.exp(-2*max(0,t-t0)),turn=.4,quack=.8*(t0<t<t0+.25))
    S.cam(lambda t:(-3+2.6*t+2.35,-2.75,1.62),lambda t:(-3+2.6*t+.38,-.70,1.43),42,5,shake=[[.1,0],[1.35,.006],[1.42,.02],[1.8,0]],fill=1)
@shot('S19',2.75,'Two me!','The numbers finally work.',[.8,1.85],vo=[('p10',.2),('p11',1.42)],close=1)
def s19(S):
    h=close_sandwich(S); fing=lambda t,sx,k,z:(lambda M,R:(dict(at=M@V((sx*.34,-.62,z)),dir=R@V((-sx*.1,-.25,1)),palm=R@V((0,-1,-.2)),grip=k,pole=R@V((sx*.8,0,-.6))),1))(S.b(t)[0],S.b(t)[0].to_3x3())
    prone_pig(S,h,dict(smile=[[0,.8],[1.4,1.0]],shock=[[0,.2],[1.35,.2],[1.5,.8]]),[1.25,2.55],head=lambda t:(0,-4+5*osc(t,1.6),4*osc(t,.8)),look=lambda t:(lerp((9,-5,1.7),S.b(t)[0]@V((-.30,-.45,1.72)),smooth((t-2.0)/.2)) if t>1.2 else S.b(t)[0]@V((-1.4,-2.2,1.45)),.7))
    head2(S,-9,lambda t:(S.b(t)[0]@V((-1.5,-2.4,1.62)) if t<1.7 else S.b(t)[0]@lerp((-1.5,-2.4,1.62),(-.9,-2.6,1.35),smooth((t-1.7)/.25)),.6),(),dict(tired=[[0,.45]]),[.6,1.6]); L=Load(S,long=True)
    for f,t in S.t(): L.sandwich(f,S.b(t)[0],t,turn=.5)
    S.cam(lambda t:(-3+2.6*t+2.15-.05*t,-2.55,1.60),lambda t:(-3+2.6*t+.38,-.72,1.46),45,5,fill=1)
@shot('S20',3.55,"I'm vegetarian",'The new head has one problem.',[.95,2.3],vo=[('v1',1.95)],close=1)
def s20(S):
    h=close_sandwich(S); prone_pig(S,h,dict(smile=[[0,1],[3.0,1],[3.2,.0]],shock=[[2.9,0],[3.15,.8]]),[.9,2.9],head=lambda t:(0,-3,3*osc(t,.6)),look=lambda t:(S.b(t)[0]@V((-.30,-.45,1.72)),.75))
    dn=lambda t:curve([[0,0],[.35,0],[.7,1],[1.45,1],[1.75,0]],t)
    head2(S,-9,lambda t:(S.b(t)[0]@lerp((-1.9,-2.6,1.60),(-1.05,.30,1.18),dn(t)),.62+.25*dn(t)),S.vo,dict(tired=[[0,.45]]),[.32,1.62]); L=Load(S,long=True)
    for f,t in S.t(): L.sandwich(f,S.b(t)[0],t,turn=.5,nod=-.1)
    S.cam(lambda t:(-3+2.6*t+1.95-.09*t,-2.50,1.62),lambda t:(-3+2.6*t+.33,-.76,1.50),48,5,focus='v',fill=1)
START={}; _t=0
for s in SHOTS: START[s['id']]=_t-s.get('skip',0)/FPS; _t+=(round(s['s']*FPS)-s.get('skip',0))/FPS     # skip: pictures left out at the head of a shot
TOTAL=_t+1.0         # a second of black at the end
def build(sh,mode,frames):
    sc=base.fresh(); LS.clear(); res,spp=QUALITY[mode]; N=round(sh['s']*FPS); fr=list(range(0,N+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); S=Stage(sh,mode,fr); S.q=(res,spp); sh['fn'](S); sc=bpy.context.scene; k=S.k
    c=bpy.data.cameras.new('Cam'); c.clip_start=.03; c.clip_end=2000; o=base.link(bpy.data.objects.new('Cam',c)); sc.camera=o; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_blades=9; c.dof.aperture_fstop=k['fstop']; c.lens=k['lens']
    ev=lambda v,t:Vector(v(t)) if callable(v) else Vector(curve([[a,list(b)] for a,b in v],t)) if isinstance(v[0],(list,tuple)) else Vector(v)
    for f,t in S.t():
        P,look=ev(k['at'],t),ev(k['look'],t); wob=V((osc(t,.27)+.5*osc(t,.5,1),osc(t,.21,2)+.5*osc(t,.43),osc(t,.33,4)))*.002
        if k['shake']: wob+=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*curve(k['shake'],t)
        P=P+wob; fo=k['focus']; fd=(S.who[fo].point('Head',S.who[fo].head['Head']+V((0,-.08,.09)),t)-P).length if fo in S.who else (look-P).length if not isinstance(fo,(int,float)) else fo
        o.location=P; o.rotation_mode='QUATERNION'; q=(look+wob*.4-P).to_track_quat('-Z','Y'); o.rotation_quaternion=q; c.dof.focus_distance=max(.3,fd)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(c.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    if k['fill']:
        l=bpy.data.lights.new('Fill','AREA'); l.shape='DISK'; l.size=1.6; l.energy=34; l.color=(1,.95,.88); lo=base.link(bpy.data.objects.new('Fill',l)); lo.visible_camera=False; lo.parent=o; lo.location=(0,.7,.2); lo.rotation_euler=(math.radians(-9),0,0)
    for ob in bpy.data.objects:
        for m in ob.modifiers:
            if m.type=='SUBSURF' and not(mode=='final' and sh.get('close') and m.render_levels==1): m.render_levels=min(m.render_levels,1 if mode!='strip' else 0)
    r=sc.render; cy=sc.cycles; r.fps=FPS; cy.denoising_prefilter='FAST'; cy.denoising_quality='BALANCED'; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transparent_max_bounces=10
    r.use_motion_blur=mode=='final'; r.motion_blur_shutter=.40; r.image_settings.compression=15; sc.view_settings.exposure=.22; r.use_persistent_data=True; return sc,N
def main():
    p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--shot'); p.add_argument('--at'); p.add_argument('--frames'); p.add_argument('--out',default='~/w/out'); p.add_argument('--res'); p.add_argument('--every',type=int,default=1); p.add_argument('--spp',type=int); p.add_argument('--threads',type=int,default=0); a=p.parse_args()
    if a.res: QUALITY[a.mode]=(tuple(map(int,a.res.split('x'))),QUALITY[a.mode][1])
    if a.spp: QUALITY[a.mode]=(QUALITY[a.mode][0],a.spp)
    for sh in SHOTS:
        if a.shot and sh['id'] not in a.shot.split(','): continue
        t0=time.time(); N=round(sh['s']*FPS); fr=None
        if a.mode=='board' or a.at: fr=[min(N,round(t*FPS)+1) for t in ([float(x) for x in a.at.split(',')] if a.at else sh['board'])]
        elif a.frames or a.every>1: x,y=map(int,a.frames.split('-')) if a.frames else (1,N); fr=list(range(x,min(N,y)+1,a.every))
        sc,N=build(sh,a.mode,fr); 
        if a.threads: sc.render.threads_mode='FIXED'; sc.render.threads=a.threads
        print('built',sh['id'],round(time.time()-t0,1),flush=True); out=f"{a.out}/{a.mode}/{sh['id']}"; os.makedirs(out,exist_ok=True)
        for f in (fr or range(1,N+1)):
            pth=f'{out}/{f:04d}.png'
            if a.mode=='final' and os.path.exists(pth): continue
            t=time.time(); sc.frame_set(f); sc.render.filepath=pth; bpy.ops.render.render(write_still=True); print(sh['id'],f,round(time.time()-t,1),flush=True)
if __name__=='__main__': main()
