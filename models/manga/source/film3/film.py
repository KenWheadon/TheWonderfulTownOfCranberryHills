"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders FINGER FOOD. MODE: board | draft | final. Re-running skips pictures already on disk.
The region trick, the render loop and the command line live in film_ns.py (from No Standing); this file builds the scenes."""
import bpy, addon_utils, sys, os, math, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
import film_ns as NS
from film_ns import auto_blinks, Cam, QUALITY, FPS
from motion import curve, smooth
import shots as SH
V=Vector
def face(h,a,fr,vo,who,T):
    import lips
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        for k,c in a.get('face',{}).items():
            if c: val[k]=val.get(k,0)+curve(c,t)
        val['blink']=min(1,bl)
        if who=='e': val['aa']=min(val['aa'],.8)
        if who=='s': val['sway']=.45*math.sin(t*1.9)+.25*math.sin(t*4.3+1)+.5*loud*math.sin(t*17); val['frown']=val.get('frown',0)*(1-bl); val['smile']=val.get('smile',0)*(1-bl)
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def gunner(d):
    """the revolver arm. gun=dict(to=point or f(t), up=second it rises, dur, shots=[...], down=second, hold=1 when already up)"""
    import shrimp as S, actor as X_
    g=d['gun']; yaw=math.radians(d['yaw']); R=Matrix.Rotation(yaw,3,'Z'); fw=R@V((0,-1,0)); sh=V((*d['at'],d.get('z',0)+1.44))+R@V((-.165,-.03,0)); kick=lambda t:max([0]+[math.exp(-(t-b)*7)*min(1,(t-b)/.03) for b in g.get('shots',[]) if t>=b])
    def go(t,a):
        if g.get('blow'):          # barrel up in front of his mouth, to blow on it
            d_=(V((0,0,1))-fw*.10).normalized(); up=(-fw-d_*(-fw).dot(d_)).normalized(); O=V((*d['at'],d.get('z',0)+1.585-.03*smooth((t-1.15)/.5)))+fw*.36-d_*.292-up*.074; return {'Right':X_.blade_hand(O,up,d_,grip=62,pole=tuple(R@V((-.6,.2,-1))))}
        u=1. if g.get('hold') else smooth((t-g['up'])/g.get('dur',.38)) if 'up' in g else 0.
        if 'down' in g: u*=1-smooth((t-g['down'])/.6)
        tg=g['to'](t) if callable(g.get('to')) else V(g.get('to',(0,0,0))); lo=sh+fw*.62-V((0,0,1.15)); k=kick(t); D=(tg-sh).length; q=lo.lerp(tg,u) if u<1 else tg; q=sh+(q-sh).normalized()*max(1.,(q-sh).length)
        o=S.aim_hand(sh+V((0,0,.01*math.sin(t*2.3))),q+V((0,0,.55*k*D)),(.40+.16*u)-.07*k,pole=tuple((R@V((-.5,.25,-1))).lerp(R@V((-.35,.9,.1)),1-u))); L=d.get('left'); r={'Right':o}
        if L: r.update(L(t,a))
        return r
    return go
def slurp(s,k,PAWS,t0):
    """the noodles of pile s stream away, from k['t'] seconds after t0, into a paw or to a point"""
    if not k: return
    a=t0+k['t']; D=k['dur']; rg=np.random.default_rng(5); n,m=s.n,s.k; dl=rg.random((n,1))*.55*D+np.linspace(0,.16*D,m)[None]; s.still_=s.still; s.still=False if not s.still else s.still; pos=s.pos; tick=s.tick; j=rg.integers(0,10**6,n); side=rg.normal(0,.10,(n,1,3)); to=k['to']
    def new_pos(t):
        P=pos(t)
        if t<a: return P
        if isinstance(to,str): p=PAWS[to]; Q=p.noodles(t)[0]; Q=Q[j%len(Q)]; E=Q[:,np.linspace(0,Q.shape[1]-1,m).astype(int)]; O=np.array(p.base(t)[0]); mid=O+np.array([0,0,.10])
        else: E=np.array(to)[None,None]+side*.4; mid=np.array(to)+np.array([.3,.3,.1])
        q=np.clip((t-a-dl)/(.45*D),0,1); q=(q*q*(3-2*q))[...,None]; B=P*.35+mid*.65+side+np.array([0,0,.12]); return P*(1-q)**2+2*q*(1-q)*B+E*q*q
    def new_tick(t):
        s.done=0; tick(t); g=max(0.,1-max(0,t-a)/(.75*D)); e=isinstance(to,str); s.o.hide_render=s.o.hide_render or t>a+D*1.2 
        if t>=a:
            s.core.scale=(g,g,max(.01,g)); s.core.hide_render=g<=.01 or s.core.hide_render; s.cap.scale=(g,g,g); s.cap.location.z=s.floor-.10*(1-g); s.cap.hide_render=g<=.02 or s.cap.hide_render
            for x in [q_[0] for q_ in s.meat]+[s.leaf]: x.location.z-=(1-g)*.35; x.hide_render=x.hide_render or g<.3
    s.pos=new_pos; s.tick=new_tick
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import bank as BK, gown, eel as EE, food as FD, base, gear as G, actor as X, props as K, people as Q, street as ST, noir as N, shrimp as S, spag, paws as PW, concert as CC
    put_=getattr(BK,'put0',BK.put); BK.put0=put_; BK.put=lambda n,*a,**k:None if n=='tree_small_02' else put_(n,*a,**k)      # no stray trees in front of the walls
    K._c.clear(); FD.reset(); base.reset(); sc=bpy.context.scene; q_=QUALITY[mode]; sc.render.fps=FPS; NF=round(shot['s']*FPS); fr=list(range(0,NF+2)) if frames is None else sorted({f+d for f in frames for d in(-1,0,1)}); T=lambda f:(f-1)/FPS; vo=shot.get('vo',[]); set_=shot['set']; TICK=[]; R=Cam(); R.tick=TICK; link=Q.link; new=lambda n,me=None:link(bpy.data.objects.new(n,me)); W=shot.get('world',{})
    def key(o,M,f,s=1.):
        o.rotation_mode='QUATERNION'; l,r,sc_=M.decompose()
        if o.get('q') is not None and Quaternion(o['q']).dot(r)<0: r.negate()
        o['q']=list(r); o.location,o.rotation_quaternion,o.scale=l,r,sc_*s
        for p in('location','rotation_quaternion','scale'): o.keyframe_insert(p,frame=f)
    def hide(o,on,f): o.hide_render=not on; o.keyframe_insert('hide_render',frame=f)
    def basis(x,z,o): z=V(z).normalized(); x=V(x); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=o; return M
    # ---- places
    THING={}
    if set_=='street':
        N.street(q_['res'],q_['spp'],False); z=SH.WK
        if W.get('hydrant',1): THING['hydrant']=N.hydrant((*SH.HYD,z))
        if W.get('trash',1): THING['trash']=N.pick('metal_trash_can',lambda n:'rust' not in n,(-.5,0,0),(*SH.TR,z),20)
        if W.get('box',1): THING['box']=N.pick('utility_box_01',lambda n:True,(0,0,0),(*SH.BX,z),0)
        if W.get('car',1): THING['car']=N.pick('covered_car',lambda n:True,(0,0,0),(*SH.CAR,0),90)
        if W.get('print'): CC.handprint(SH.PR)
    elif set_=='past': CC.past(q_['res'],q_['spp'])
    elif set_=='concert': CC.stage(q_['res'],q_['spp'])
    elif set_ in('office','chief'):
        d=N.office(set_=='chief',W.get('open',True),door=1. if W.get('door') is not None else 0.,bright=W.get('bright',1.))
        if W.get('door') is not None:
            for f in fr: d.rotation_euler=(0,0,1.45*smooth((T(f)-W['door'][0])/W['door'][1])); d.keyframe_insert('rotation_euler',frame=f)
        z=N.DT
        if set_=='office':
            if W.get('phone',1): THING['phone']=N.phone((-.55,.42,z),8)
            if W.get('lamp',1): THING['lamp']=N.lamp((0,.50,z))
            if W.get('fern',1): THING['fern']=N.fern((.55,.45,z))
        else:
            THING['phone']=N.phone((-.62,.62,z),170)
            if W.get('mirror',1): THING['mirror']=N.mirror((N.X1-.005,-.45,1.62),-90)
            pl=Q.prim('box',V((0,.25,z+.035)),(.36,.05,.07),Q.mat('Plate',(.10,.05,.025),.35),bevel=.006); N.SP.text('CHIEF EEL',(0,.223,z+.036),.048,Q.mat('PlateInk',(.85,.65,.28),.3,1.),(90,0,0),.001)
    elif set_=='title': N.card(q_['res'],q_['spp'])
    # ---- people
    A={}; MK=dict(s=lambda d:S.shrimp(),c=lambda d:gown.clown(),l=lambda d:N.client(),e=lambda d:EE.eel(),h=lambda d:PW.man(),hx=lambda d:PW.man(True),arms=lambda d:PW.man(only=True))
    for w in('s','c','l','e','h','hx','arms'):
        n_='hero' if w=='s' else w
        if n_ not in shot: continue
        d=shot[n_]; h=MK[w](d); d.setdefault('blinks',auto_blinks(shot['id'],w,shot['s'])); 
        if w=='s' and 'gun' in d: d['hands']=gunner(d)
        kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','fling','plant') if x in d}; a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d
        if 'travel' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); v=j-i
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a; a.bake(fr); face(a.p,d,fr,vo,w[0],T); print(shot['id'],w,'mouth',tuple(round(x,2) for x in a.mouth(0)),'end',tuple(round(x,2) for x in a.mouth(shot['s'])))
        for lim,sg in(('until',1),('since',0)):
            if lim in d:
                for o in a.p.parts.values(): [hide(o,(T(f)<d[lim])==bool(sg),f) for f in fr]
    PAWS={}
    if 'h' in A and 'paws' in shot:
        pc=shot['paws']; t1=max(T(f) for f in fr)+.1
        for S_ in('Left','Right'):
            k={x:y for x,y in pc.items() if x not in('Left','Right')}; k.update(pc.get(S_,{})); po=k.pop('pose',None); kick=k.pop('kick',None); k.setdefault('floor',A['h'].z)
            if 'since' in A['h'].d: k['hide']=lambda t,q=A['h'].d['since']:t<q
            if kick is not None: k['jolt']=kick
            k['m']=max(9,int(k.get('m',17)*.55)); k['rad']=.0072; nr=k.get('nr')      # drawn, not filmed: fewer and thicker noodles, each with an outline (melt.split)
            if nr: k['nr']=lambda t,nr=nr:nr(t)*1.55
            p=PW.Paw(A['h'],S_,t1=t1,**k); PAWS[S_]=p; p.sk.o['per']=34*6; p.palm.o['per']=30*6
            if po: p.pose=lambda t,po=po,p=p:po(t,p)
            TICK.append(p)
    for b_ in shot.get('puffs',[]): FD.puff(fr,T,b_[0],V(b_[1]),b_[2],7,11,(.95,.80,.55),life=.55)
    for b_,g_ in shot.get('gunfx',[]): FD.flash(fr,T,b_,V(g_),420)
    if 'drop' in shot:          # a meatball lets go, bounces and rolls off
        t0,S_=shot['drop']; o=new('meatball',FD.blob(9,.027,FD.BEEF(),squash=.95,sub=3,amp=.18)); p=PAWS[S_]; 
        for f in fr:
            t=T(f); O=V(tuple(p.guide(min(t,t0))[2,6])); u=max(0,t-t0); z0=A['h'].z+.026; q=O+V((-.035,-.03,0)); tf=math.sqrt(2*(q.z-z0)/9.8); v=max(0,u-tf)
            z=q.z-4.9*u*u if u<tf else z0+.10*abs(math.sin(v*8.5))*math.exp(-v*4.5); key(o,Matrix.Translation((q.x-.42*v-.05*u,q.y-.22*v,z))@Matrix.Rotation(-u*4-v*9,4,'Y'),f)
    if 'keyball' in shot:       # one rolls along the keyboard
        a_,b_=shot['keyball']; o=new('meatball',FD.blob(4,.030,FD.BEEF(),squash=.97,sub=3,amp=.12))
        for f in fr: t=T(f); u=max(0,min(1,(t-a_)/(b_-a_))); x=.50-1.16*u; z=CC.KZ+.030+.010*abs(math.sin(u*40)); d_=max(0,t-b_); key(o,Matrix.Translation((x-.5*d_,-.045,z-4.9*d_*d_+max(0,a_-t)*1.6))@Matrix.Rotation(-(u*1.16)/.03,4,'Y'),f,1. if t>a_-.35 else .001)
    if 'gunat' in shot:
        g=S.revolver(); [key(g,shot['gunat'](T(f)),f) for f in fr]
    if 'dip' in shot:           # sauce on the finger
        o=new('dab',FD.blob(2,.011,FD.SAUCE() if hasattr(FD,'SAUCE') else spag.SAUCE(),squash=.8,sub=2,amp=.2)); a=A['s']; H_=a.head
        for f in fr: t=T(f); key(o,Matrix.Translation(a.point('RightHandIndex3',a.tail['RightHandIndex3'],t)),f,max(.01,1-smooth((t-.75)/.25)))
    c=A.get('c'); bag=None
    if c:
        bag=new('bag',ST.bag_mesh())
        for f in fr: t=T(f); W_=c.world(t).to_3x3(); fw=W_@V((0,-1,0)); g=c.grip('Left',t).translation; key(bag,basis(W_@V((1,0,0)),V((0,0,1))-fw*.12,g+fw*.015+V((0,0,.035))-(W_@V((1,0,0)))*.05),f,1.05)
    # ---- the gun and its shots
    if 's' in A and 'gun' in A['s'].d:
        a=A['s']; g=S.revolver(); st=N.star(); D=a.d['gun']; smoke=D.get('smoke')
        for f in fr:
            t=T(f); M=S.gun_matrix(a,t); key(g,M,f); on=[b for b in D.get('shots',[]) if 0<=t-b<.085]; key(st,M@Matrix.Translation(S.MUZZLE)@Matrix.Rotation(f*1.3,4,'Y'),f,1. if on and t-on[0]<.045 else .6); hide(st,bool(on),f)
        for i,b in enumerate(D.get('shots',[])): mz=S.gun_matrix(a,b)@S.MUZZLE; dr=(S.gun_matrix(a,b).to_3x3()@V((0,-1,0))); FD.flash(fr,T,b,mz+dr*.10,D.get('watts',260)); FD.puff(fr,T,b+.03,mz+dr*.08,.17,6,3+i,(.75,.75,.78),life=1.1)
        if smoke is not None:      # a curl of smoke, until he blows on it
            for i in range(14): b=-1.6+i*.22; b<smoke and FD.puff(fr,T,b,S.gun_matrix(a,max(0,b))@S.MUZZLE+V((.01*math.sin(i*2),0,.02)),.040,2,30+i,(.8,.8,.84),slow=.75,life=1.3)
    # ---- what gets shot
    for i,k in enumerate(shot.get('hit',[])):
        t0=k['t']; who=k['what']; OB=list(A[who].p.parts.values()) if who in A else list(THING[who]) if who in THING else []
        f0=round(t0*FPS)+1; sc.frame_set(f0)
        if who in A and frames is None or who in A and f0 in fr: pass
        elif who in A: A[who].bake([f0]); 
        bpy.context.view_layer.update(); at=k.get('at') or tuple(A[who].at)[:2]; src=OB if who!='paws' else np.concatenate([p.noodles(t0)[0].reshape(-1,3) for p in PAWS.values()]); s=spag.Spag(src,at,t0,floor=k.get('z',0),seed=i+3,**k.get('k',{})); TICK.append(s); who=='paws' and [setattr(p,'hide',lambda t,t0=t0:t>=t0) for p in PAWS.values()]; slurp(s,k.get('slurp'),PAWS,t0); L=OB+([bag] if who=='c' and not k.get('keep') else [])
        for o in L:
            for f in fr: hide(o,T(f)<t0,f)
        ce=V((*at,k.get('z',0)+k.get('mid',.9))); k.get('puff',.55) and FD.puff(fr,T,t0,ce,k.get('puff',.55),7,20+i,(.95,.80,.55),life=.55)
        if k.get('keep'):        # what they were wearing lands on top
            o=bag if k['keep']=='bag' else N.beads((.115,.11),46,.0085) if k['keep']=='pearls' else S.fedora((0,0,0)) if k['keep']=='hat' else N.badge(); h0=k.get('h0',1.5); zt=s.top()+k.get('dz',0.); tl=t0+.34; tn=math.sqrt(2*max(.01,h0-zt)/9.8)
            for f in fr:
                t=T(f)
                if o is bag and t<t0: continue
                u=max(0,t-tl); z=h0-4.9*u*u; v=t-tl-tn
                if v>0: z=zt+.10*abs(math.sin(v*11))*math.exp(-v*7)
                w=min(1,u/tn); key(o,Matrix.Translation((*at,z))@Matrix.Rotation(k.get('rot',(0,0,0))[2]+(1-w)*1.5*(o is not bag),4,'Z')@Matrix.Rotation(w*k.get('rot',(0,0,0))[0]+(.5*math.sin(u*9)*(1-w)),4,'X'),f,k.get('ks',1.)); hide(o,t>=t0 or o is bag,f)
    for i,k in enumerate(shot.get('piles',[])):
        s=spag.Spag(None,k['at'],-9,floor=k.get('z',0),still=True,seed=k.get('seed',3),**k.get('k',{})); TICK.append(s); slurp(s,k.get('slurp'),PAWS,0.); kp=k.get('keep')
        if kp: o=new('bag2',ST.bag_mesh()) if kp=='bag' else N.beads((.115,.11),46,.0085) if kp=='pearls' else N.badge() if kp=='badge' else S.fedora((0,0,0)); o.matrix_world=Matrix.Translation((*k['at'],s.top()+k.get('dz',0)))@Matrix.Rotation(k.get('rot',(0,0,0))[2],4,'Z')@Matrix.Rotation(k.get('rot',(0,0,0))[0],4,'X')@Matrix.Scale(k.get('ks',1.),4)
    # ---- a phone that rings while it is a pile, noodles on a fork
    if 'ring' in shot and 'phone' in THING:
        L=THING['phone']; M0=[o.matrix_world.copy() for o in L]
        for f in fr:
            t=T(f); on=any(a_<=t<b_ for a_,b_ in shot['ring'])
            for o,m in zip(L,M0): key(o,Matrix.Translation((.0035*math.sin(t*140)*on,0,(.004+.010*(o.name.startswith('handset')))*abs(math.sin(t*95))*on))@m,f)
    if 'noodle' in shot:
        class Strand:                # a few noodles between two moving places
            def __init__(s_,fn,n): s_.fn=fn; P=fn(0.); me=bpy.data.meshes.new('strand'); s_.sg=object.__new__(spag.Spag); s_.sg.sides=8; s_.sg.rad=.0046; v,F=s_.sg.skin(np.array(P,float)); me.from_pydata(v.tolist(),[],F.tolist()); me.shade_smooth(); me.materials.append(spag.pasta()); at=me.attributes.new('sauce','FLOAT','POINT'); at.data.foreach_set('value',np.full(len(v),shot['noodle'].get('sauce',-.1),np.float32)); s_.o=link(bpy.data.objects.new('runner_strand',me))
            def tick(s_,t): s_.o.data.vertices.foreach_set('co',s_.sg.skin(np.array(s_.fn(t),float))[0].astype(np.float32).ravel()); s_.o.data.update()
        k=shot['noodle']; a=A['s']; fk=None
        if k['kind']=='phone':
            def fn(t):
                g=a.grip('Left',t); h=g.translation; up=(g.to_3x3().col[2]).normalized(); P=[]; e=V(k['pile'])
                for i in range(60):
                    u=i/59
                    if u<.22: p=h+up*(.11-.11*u/.22)+V((0,.0,.012*math.sin(u*30)))
                    else: w=(u-.22)/.78; p=h.lerp(e,w)+V((.03*math.sin(w*9+t*1.4)*w*(1-w)*2,0,-.32*math.sin(pi_*w)*(1-w*.4)-.0*w)); p=p+V((.012*math.sin(w*40),0,0))*(1-w)
                    P.append(tuple(p))
                return [P]
            pi_=math.pi; TICK.append(Strand(fn,1))
        else:
            fk=N.fork(); sl=k['slurp']; rr=random.Random(4); H=[(rr.uniform(-.024,.024),rr.uniform(-.020,.020),rr.uniform(.13,.26),rr.uniform(0,6)) for _ in range(14)]
            for f in fr: t=T(f); g=a.grip('Right',t); key(fk,Matrix.Translation(g.translation)@g.to_3x3().to_4x4()@Matrix.Translation((0,0,.10)),f)
            tip=lambda t:(lambda g:g.translation+g.to_3x3()@V((0,0,.135)))(a.grip('Right',t))
            def fn(t):
                c=tip(t); m=a.mouth(t); u=smooth((t-sl[0])/(sl[1]-sl[0])); near=smooth((t-sl[0]+.35)/.3); O=[]
                for i,(x,y,L_,p) in enumerate(H):
                    top=c+V((x,y,.012)); P=[]; Lh=L_*(1-u)+.004
                    for j in range(26):
                        w=j/25
                        if w<.35: b=w/.35; q=top.lerp(m+V((x*.8,.012,y*.3)),near*(1-b)) if near>0 else top+V((.012*math.cos(b*9+p),.012*math.sin(b*9+p),0)); 
                        else: b=(w-.35)/.65; q=(m if u>.05 else top)+V((x*(1-.2*b)+.013*math.sin(t*(9+30*u)+p+b*7)*b,y-.006,-Lh*b)) if u>.05 else top+V((.012*math.sin(t*5+p+b*7)*b,0,-Lh*b))
                        P.append(tuple(V(q).lerp(m+V((x*.15,.015,y*.15)),smooth((u-.30)/.6))))
                    O.append(P)
                return O
            TICK.append(Strand(fn,9))
    # ---- the camera
    cam=shot['cam']; cd=bpy.data.cameras.new('Cam'); o=new('Cam',cd); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.sensor_width=36; mv=lambda v:isinstance(v[0],(list,tuple)); cv=lambda v,t:V(curve(v,t)) if mv(v) else V(v); lq=None; R.locked=not(mv(cam['at']) or mv(cam['look']))
    SHK=[k['t'] for k in shot.get('hit',[])]; 
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); e=sum(math.exp(-(t-b)*9) for b in SHK if t>=b)*shot.get('shake',.018); wob=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*e; Pp=pos+wob; fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else V(curve(fo,t)) if mv(fo) else V(fo); r=(look+wob*.4-Pp).to_track_quat('-Z','Y')
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=cam['lens']; cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    for l in shot.get('fill',[]): G.area(*l)
    if 'dim' in shot:                # the lamp is gone, and so is most of the light
        for l in [x for x in bpy.data.objects if x.type=='LIGHT' and x.name[:5]!='Flash']:
            e0=l.data.energy
            for f in fr: l.data.energy=e0*(1 if T(f)<shot['dim'] else .45); l.data.keyframe_insert('energy',frame=f)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.max_bounces=2; cy.diffuse_bounces=1; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=False; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',.6 if set_=='street' else .1 if set_=='past' else .75 if set_=='concert' else .4 if set_=='title' else .85); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    def tick(f): sc.frame_set(f); [x.tick(T(f)) for x in TICK]
    R.A=A; R.THING=THING; R.PAWS=PAWS; R.bag=None; R.T=T; R.hits=[(*(k.get('at') or tuple(A[k['what']].at)[:2]),k.get('z',0)+k.get('mid',.9)) for k in shot.get('hit',[])]; R.go=tick; R.N=NF; R.sc=sc; R.anim=bool(shot.get('hit')) or bool(shot.get('piles')) or 'paws' in shot or 'arms' in shot or bool((A['s'].d.get('gun') or {}).get('shots') if 's' in A else 0) or 'dim' in shot; return R
if __name__=='__main__': NS.BUILD[0]=build; NS.main()
