"""film.py MODE [--shot S01,S02] [--at t1,t2] : renders the TONY'S PIZZA commercial (and still knows the sets of FRESH PASTA). MODE: board | draft | final. Re-running skips pictures already on disk.
The region trick, the render loop and the command line live in film_ns.py (from No Standing); this file builds the scenes."""
import bpy, addon_utils, sys, os, math, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
import film_ns as NS
from film_ns import auto_blinks, Cam, QUALITY, FPS
from motion import curve, smooth
V=Vector; pi_h=math.pi/2
def face(h,a,fr,vo,who,T):
    import lips; vo=[k for k in vo if k[0] in lips.TEXT]      # lines that are not recorded yet: the mouth goes by face
    for f in fr:
        t=T(f); v,loud=lips.mouth(vo,t,who); val={k:x*1.1 for k,x in v.items()}; cl=max(v['mm'],v['ff']); val['aa']=max(val['aa'],.5*loud*(1-cl)*(1-.7*v['oo'])); bl=min(1,max([0]+[1-abs(t-b)/.10 for b in a.get('blinks',[])])*1.4)
        if 'shut' in a: bl=max(bl,smooth((t-a['shut'])/.12)*(1-smooth((t-a['open'])/.05) if 'open' in a else 1))
        if 'loud' in a: y=a['loud']*loud*(1-cl); val['yell']=.60*y; val['aa']*=1.05   # shouting: the whole jaw
        if who in('m','v','y'): val['aa']*=1.35      # these two shout
        for k,c in a.get('face',{}).items():
            if c: val[k]=val.get(k,0)+curve(c,t)*(.12 if k=='aa' and any(n[0]==who for n,*_ in vo) else 1)      # a mouth that has a recorded line opens for the words, not all the time
        val['blink']=min(1,bl)
        if who=='s': val['sway']=.45*math.sin(t*1.9)+.25*math.sin(t*4.3+1)+.5*loud*math.sin(t*17); val['frown']=val.get('frown',0)*(1-bl); val['smile']=val.get('smile',0)*(1-bl)
        if who=='d': val['aa']*=.85; val['lidA']=2*bl if bl<.5 else 2-2*bl; val['lidB']=max(0,2*bl-1); val['shock']=val.get('shock',0)*(1-bl)
        for ob in h.parts.values():
            if ob.data.shape_keys:
                for kb in ob.data.shape_keys.key_blocks[1:]: kb.slider_min=-1; kb.slider_max=2; kb.value=val.get(kb.name,0); kb.keyframe_insert('value',frame=f)
def gunner(d):
    """the revolver arm. gun=dict(to=point or f(t), up=second it rises, dur, shots=[...], down=second, hold=1 when already up)"""
    import shrimp as S, actor as X_
    g=d['gun']; yaw=math.radians(d['yaw']); R=Matrix.Rotation(yaw,3,'Z'); fw=R@V((0,-1,0)); sh=V((*d['at'],d.get('z',0)+1.44))+R@V((-.165,-.03,0)); kick=lambda t:max([0]+[math.exp(-(t-b)*7)*min(1,(t-b)/.03) for b in g.get('shots',[]) if t>=b]+[.13*math.exp(-(t-b)*16)*min(1,(t-b)/.03) for b in g.get('dry',[]) if t>=b])
    def go(t,a):
        if g.get('blow'):          # barrel up in front of his mouth, to blow on it
            d_=(V((0,0,1))-fw*.10).normalized(); up=(-fw-d_*(-fw).dot(d_)).normalized(); O=V((*d['at'],d.get('z',0)+1.585-.03*smooth((t-1.15)/.5)))+fw*.36-d_*.292-up*.074; return {'Right':X_.blade_hand(O,up,d_,grip=62,pole=tuple(R@V((-.6,.2,-1))))}
        if g.get('load'):          # muzzle down in front of the chest, cylinder out to his left
            b_=1-smooth((t-g['load']['shut']-.35)/.3) if g['load'].get('lift') else 1; d_=(fw*(.45+.6*(1-b_))-V((0,0,1.))*b_).normalized(); up=(fw+V((0,0,.4))); up=(up-d_*up.dot(d_)).normalized(); O=V((*d['at'],d.get('z',0)+1.27))+fw*.31+R@V((-.05,0,0))+V((0,0,.004*math.sin(t*3))); r={'Right':X_.blade_hand(O,up,d_,grip=62,pole=tuple(R@V((-.6,.3,-.8))))}; L=d.get('left'); L and r.update(L(t,a)); return r
        u=1. if g.get('hold') else smooth((t-g['up'])/g.get('dur',.38)) if 'up' in g else 0.
        if 'down' in g: u*=1-smooth((t-g['down'])/.6)
        tg=V(g['to'](t)) if callable(g.get('to')) else V(g.get('to',(0,0,0))); lo=sh+fw*.62-V((0,0,1.15)); k=kick(t); D=(tg-sh).length; q=lo.lerp(tg,u) if u<1 else tg; q=sh+(q-sh).normalized()*max(1.,(q-sh).length)
        o=S.aim_hand(sh+V((0,0,.01*math.sin(t*2.3))),q+V((0,0,.55*k*D)),(.40+.16*u)-.07*k,pole=tuple((R@V((-.5,.25,-1))).lerp(R@V((-.35,.9,.1)),1-u))); L=d.get('left'); r={'Right':o}
        if L: r.update(L(t,a))
        if 'glasses' in d and d['glasses'].get('hand',1): import mel; r.update(mel.shade_hand(d['glasses'])(t,a))
        return r
    return go
EXPO=dict(lair=.55,diner=.15,shop=.40,gum=.12,trap=.35,think=.25,law=.35,lawbook=.45,rug=.38,rugbook=.38,book=.45,pizza=.15,box=.45,kitchen=.62,evening=.75,gym=.52,library=.55,street=.6,title=.4,clinic=.35,theatre=.7,hall=.6,ward=.5,couch=.75,lab=.5,pad=.55,space=.35)
def link_(me,name='runner_x'): o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def build(shot,mode,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    import bank as BK, gown, eel as EE, food as FD, base, gear as G, actor as X, props as K, people as Q, street as ST, noir as N, shrimp as S, spag, mel as ME, opinion as O, home as HM, noise as NO, pasta as PA, pizza as PZ, rugs as RG, law as LA, v3 as V3, gum as GU, trap as TP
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
    if set_ in V3.SETS: V3.place(shot,fr,T,key,hide,THING,TICK)
    elif set_=='street':
        N.CLEAR[:]=W.get('clear',[]); THING['hydrant']=N.street(q_['res'],q_['spp'],W.get('hydrant',False))
        if W.get('can'): THING['can']=N.pick('metal_trash_can',lambda n:'rust' not in n,(-.5,0,0),(*W['can'],N.WALK))
        if W.get('hydhat'): THING['hydhat']=S.fedora((0,0,0)); THING['hydhat'].matrix_world=Matrix.Translation(W['hydhat'])@Matrix.Rotation(-pi_h,4,'Z')
    elif set_=='library': NO.library()
    elif set_ in('clinic','theatre','hall','ward','couch','lab','space'): getattr(O,set_)()
    elif set_=='pad': O.pad(shot.get('day',0)); shot.get('day') or O.gantry()
    elif set_=='lair':
        d=ME.lair(W.get('door'),W.get('open',True)); THING['lamp']=N.lamp((-.55,.50,N.DT)) if W.get('lamp',1) else []
        if W.get('door') is not None and 'swing' in W:
            for f in fr: d.rotation_euler=(0,0,1.45*smooth((T(f)-W['swing'][0])/W['swing'][1])); d.keyframe_insert('rotation_euler',frame=f)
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
    elif set_=='title': PA.card(q_['res'],q_['spp'])
    elif set_ in('kitchen','evening'):
        PA.kitchen(set_=='evening')
        if W.get('bowl',1): bw,THING['cereal']=PA.cereal(PA.BOWL,PA.TH); THING['bowl']=[bw]
        if W.get('cereal')==0: [bpy.data.objects.remove(o) for o in THING.pop('cereal')]
        if W.get('lunch'): THING['lunch']=[PA.lunchbox(*W['lunch'])]
        if set_=='evening': THING['photo']=[o for o in bpy.data.objects if o.type=='MESH' and o.parent and o.parent.name.startswith('picture')]
    elif set_=='pizza': PZ.shop()
    elif set_=='book': PZ.book(q_['res'],q_['spp'])
    elif set_=='rug': RG.shop(FPS,fr,shot.get('tick0',NS.START.get(shot['id'],0) if hasattr(NS,'START') else 0),shot.get('ticker','ad'))
    elif set_=='rugbook': RG.book(FPS,fr)
    elif set_=='law': LA.court()
    elif set_=='lawbook':
        cd_=LA.book(); cd_.matrix_world=Matrix.Translation(shot['cardat'][0])@Matrix.Rotation(shot['cardat'][1][2],4,'Z')@Matrix.Rotation(shot['cardat'][1][1],4,'Y')@Matrix.Rotation(shot['cardat'][1][0],4,'X')
    elif set_=='box': PZ.title(q_['res'],q_['spp'])
    elif set_=='gym':
        PA.gym(); W.get('bucket',1) and PA.bucket(PA.BKT)
        if W.get('tripod',1): THING['camera']=PA.tripod(PA.TRI,PA.TH_)
    # ---- people
    A={}; MK=V3.MAKE if set_ in V3.SETS else LA.MAKE if set_=='law' else RG.MAKE if set_=='rug' else PZ.MAKE if set_ in('pizza','box') else PA.MAKE
    for w in MK:
        n_='hero' if w=='s' else w
        if n_ not in shot: continue
        d=shot[n_]; h=MK[w](d); d.setdefault('blinks',auto_blinks(shot['id'],w,shot['s'])); 
        if w=='s' and 'gun' in d: d['hands']=gunner(d)
        kw={x:d[x] for x in('time','t0','look','lean','floor','z','root','hands','pin','fling','plant','legs','path','post','curl') if x in d}; a=X.Actor(h,d['clip'],at=d['at'],yaw=d['yaw'],**kw); a.d=d
        if 'travel' in d: i,j=(a.c.sample(a.ct(x))[0][0] for x in d['travel']); v=j-i
        else: v=a.c.sample(a.ct(0))[1][0]@np.array([0,-1,0])
        a.turn=-(math.atan2(v[1],v[0])+math.pi/2); a._memo.clear(); A[w]=a; a.bake(fr); face(a.p,d,fr,vo,d.get('voice',w),T); print(shot['id'],w,'mouth',tuple(round(x,2) for x in a.mouth(0)),'end',tuple(round(x,2) for x in a.mouth(shot['s'])))
    c=None; bag=None
    if 'e' in A and set_ in('pizza','box'): a=A['e']; a.p.gaze(fr,T,a.d.get('gaze',lambda t:(0,0))); a.p.pupil(fr,T,a.d.get('pupil',lambda t:1.))
    if set_ in V3.SETS: V3.extras(shot,A,fr,T,key,hide,THING,TICK)
    else: NO.extras(shot,A,fr,T,TICK,key,hide,THING)
    if set_=='law':
        LA.extras(shot,A,fr,T,key,hide,THING)
        a=A.get('d')
        if a:
            wing=a.d.get('wing',lambda t:(.92+.02*math.sin(t*2),0))
            for f in fr:
                for sx,M_ in a.p.wings.at(a,T(f),*wing(T(f))).items(): key(a.p.wings.o[sx],M_,f)
    if set_ in('rug','rugbook'): RG.extras(shot,A,fr,T,key,hide,THING)
    if set_ in('pizza','box'): PZ.extras(shot,A,fr,T,key,hide,THING)
    if 'held' in shot:          # something in a hand: held=dict(who,hand,thing='birdie',off,rot,t0,t1)
        for k in shot['held']:
            o=getattr(PA,k['thing'])(); ac=A[k['who']]
            if k.get('name'): THING[k['name']]=[o]
            for f in fr: t=T(f); g=ac.grip(k['hand'],t); key(o,Matrix.Translation(g.translation)@g.to_3x3().to_4x4()@Matrix.Translation(k.get('off',(0,0,.03)))@Matrix.Rotation(k.get('rx',0),4,'X')@Matrix.Rotation(k.get('rz',0),4,'Z'),f)
    if 'mop' in shot:           # the janitor's mop runs through both his hands down to the floor
        o=PA.mop(); aj=A[shot['mop']]
        for f in fr:
            t=T(f); r=aj.grip('Right',t).translation; l=aj.grip('Left',t).translation; d=(r-l).normalized()
            if d.z>-.2: d=(d+V((0,0,-1))).normalized()
            p=r+d*(r.z/max(.2,-d.z)); M=basis(V((0,0,1)).cross(d) if abs(d.z)<.99 else V((1,0,0)),-d,p+V((0,0,.12))); key(o,M,f)
    if 'flash' in shot: FD.flash(fr,T,shot['flash'],V((PA.TRI[0],PA.TRI[1]+.02,PA.TH_+.12)),1400,(1,.97,.92))
    # ---- the gun and its shots
    if 's' in A and 'gun' in A['s'].d:
        a=A['s']; D=a.d['gun']; g,cy=S.revolver(True) if D.get('load') else (S.revolver(),None); st=N.star(); smoke=D.get('smoke')
        if cy: NO.loading(cy,fr,T,key,lambda t:S.gun_matrix(a,t),D['load'])
        for f in fr:
            t=T(f); M=S.gun_matrix(a,t); key(g,M,f); on=[b for b in D.get('shots',[]) if 0<=t-b<.085]; key(st,M@Matrix.Translation(S.MUZZLE)@Matrix.Rotation(f*1.3,4,'Y'),f,1. if on and t-on[0]<.045 else .6); hide(st,bool(on),f)
        for k in shot.get('hit',[]):
            if k['what']=='s': [hide(o_,T(f)<k['t'],f) for o_ in [g]+list(g.children_recursive) for f in fr]
        for i,b in enumerate(D.get('shots',[])): mz=S.gun_matrix(a,b)@S.MUZZLE; dr=(S.gun_matrix(a,b).to_3x3()@V((0,-1,0))); FD.flash(fr,T,b,mz+dr*.10,D.get('watts',260)); FD.puff(fr,T,b+.03,mz+dr*.08,.17,6,3+i,(.75,.75,.78),life=1.1)
        if smoke is not None:      # a curl of smoke, until he blows on it
            for i in range(14): b=-1.6+i*.22; b<smoke and FD.puff(fr,T,b,S.gun_matrix(a,max(0,b))@S.MUZZLE+V((.01*math.sin(i*2),0,.02)),.040,2,30+i,(.8,.8,.84),slow=.75,life=1.3)
    # ---- what gets shot
    for i,k in enumerate(shot.get('hit',[])):
        if shot.get('_x'): break
        t0=k['t']; who=k['what']; OB=(list(A[who].p.parts.values())+(list(A[who].p.wings.o.values()) if who=='d' else [])) if who in A else list(THING[who])
        f0=round(t0*FPS)+1; sc.frame_set(f0)
        if who in A and frames is None or who in A and f0 in fr: pass
        elif who in A: A[who].bake([f0]); 
        bpy.context.view_layer.update(); at=k.get('at') or tuple(A[who].at)[:2]; s=spag.Spag(OB,at,t0,floor=k.get('z',0),seed=i+3,**k.get('k',{})); TICK.append(s); L=OB+[]
        for o in L:
            for f in fr: hide(o,T(f)<t0,f)
        ce=V(k['pc']) if 'pc' in k else V((*at,k.get('z',0)+k.get('mid',.9))); FD.puff(fr,T,t0,ce,k.get('puff',.55),7,20+i,(.95,.80,.55),life=.55)
        if k.get('keep'):        # what they were wearing lands on top
            o=V3.KEEP[k['keep']]() if k['keep'] in V3.KEEP else NO.keepers(k['keep']) if k['keep'] in('baguette','beret','specs') else RG.toupee() if k['keep']=='toupee' else PZ.paper_hat() if k['keep']=='cookhat' else N.beads((.115,.11),46,.0085) if k['keep']=='pearls' else ME.hat() if k['keep']=='melhat' else THING['hydhat'] if k['keep']=='hydhat' else S.fedora((0,0,0)) if k['keep']=='hat' else N.badge(); h0=k.get('h0',1.5); zt=s.top()+k.get('dz',0.); tl=t0+.34; tn=math.sqrt(2*max(.01,h0-zt)/9.8)
            for f in fr:
                t=T(f)
                if o is bag and t<t0: continue
                if k['keep']=='hydhat' and t<t0: key(o,Matrix.Translation(W['hydhat'])@Matrix.Rotation(-pi_h,4,'Z'),f); continue
                u=max(0,t-tl); z=h0-4.9*u*u; v=t-tl-tn
                if v>0: z=zt+.10*abs(math.sin(v*11))*math.exp(-v*7)
                w=min(1,u/tn); key(o,Matrix.Translation((*at,z))@Matrix.Rotation(k.get('rot',(0,0,0))[2]+(1-w)*1.5*(o is not bag),4,'Z')@Matrix.Rotation(w*k.get('rot',(0,0,0))[0]+(.5*math.sin(u*9)*(1-w)),4,'X'),f,k.get('ks',1.)); [hide(q,t>=t0,f) for q in [o]+list(o.children)]
    for i,k in enumerate(shot.get('piles',[])):
        s=spag.Spag(None,k['at'],-9,floor=k.get('z',0),still=True,seed=k.get('seed',3),**k.get('k',{})); TICK.append(s); kp=k.get('keep')
        if kp: o=V3.KEEP[kp]() if kp in V3.KEEP else NO.keepers(kp) if kp in('baguette','beret','specs') else RG.toupee() if kp=='toupee' else N.beads((.115,.11),46,.0085) if kp=='pearls' else N.badge() if kp=='badge' else ME.hat() if kp=='melhat' else S.fedora((0,0,0)); o.matrix_world=Matrix.Translation((*k['at'],s.top()+k.get('dz',0)))@Matrix.Rotation(k.get('rot',(0,0,0))[2],4,'Z')@Matrix.Rotation(k.get('rot',(0,0,0))[0],4,'X')@Matrix.Scale(k.get('ks',1.),4)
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
        k=shot['noodle']; a=A[k.get('who','s')]; fk=None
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
    # ---- eye beams, the ball, sunglasses, the card
    if 'm' in A:
        am=A['m']; bm=bpy.data.materials['BeadEyeB']; B=shot.get('beams',[]); ch=shot.get('charge')
        class Glow:
            def tick(s_,t): k=max([0]+[smooth((t-b['t0']+.45)/.4)*(1-smooth((t-b['t1'])/.25)) for b in B]+([smooth((t-ch[0])/ch[1])] if ch else [])); ME.glow(bm,4*k)
        TICK.append(Glow())
        for b in B:
            def path(t,b=b,a=am):
                E=ME.eyes(a,t); out=[]
                for i,e in enumerate(E):
                    sx=(-1,1)[i]; q=b['to'](t) if callable(b['to']) else V(b['to'])
                    if b.get('shades'): hm=ME.headm(A['s'],t); q=hm@V((-sx*.069,-.185,.263))
                    else: q=q+V((sx*b.get('gap',.05)*.5,0,0)) if b.get('axis','x')=='x' else q+V((0,sx*b.get('gap',.05)*.5,0))
                    P=[e,q]
                    if 'back' in b: bk=b['back'](t) if callable(b['back']) else V(b['back']); P.append(bk+V((sx*.05,0,0)))
                    out.append(P)
                return out
            TICK.append(ME.Beams(path,b['t0'],b['t1'],b.get('speed',16.),b.get('light',60)))
    if 'rays' in shot:            # beams whose owner is out of the picture
        for b in shot['rays']: TICK.append(ME.Beams(lambda t,b=b:[[V(p)+V((sx*.069,0,0)) if j==0 else V(p)+V((sx*b.get('gap',.05)*.5,0,0)) if j<len(b['pts'])-1 or not b.get('shades') else ME.headm(A['s'],t)@V((-sx*.069,-.185,.263)) for j,p in enumerate(b['pts'])] for sx in(-1,1)],b['t0'],b['t1'],b.get('speed',16.),b.get('light',60)))
    if 'ball' in shot:
        k=shot['ball']; bl=ME.Ball(k['at'],(lambda t,k=k:curve(k['R'],t)),k.get('t0',-9),k.get('t1',99)); TICK.append(bl)
        if 't1' in k:
            pts=bl.points(k['t1']); pts=np.concatenate([pts]*2); TICK.append(spag.Spag(pts,k['at'][:2],k['t1'],floor=k.get('floor',N.DT),hold=.05,seed=8,**k.get('k',{})))
    if 's' in A and 'glasses' in A['s'].d:
        ag=A['s']; k=ag.d['glasses']; o=ME.shades()
        for f in fr: t=T(f); key(o,ME.headm(ag,t)@Matrix.Translation(ME.shade_off(t,k)[0]),f); hide(o,t>k['t0']-.45,f)
    if isinstance(shot.get('card'),dict):
        k=shot['card']; o=ME.card(); ac=A[k['who']]
        for f in fr:
            t=T(f); g=ac.grip(k['hand'],t); p=g.translation; fw=V(k['face']).normalized(); M=basis(V((0,0,1)).cross(fw),V((0,0,1)),p+V(k.get('off',(0,0,.03)))); key(o,M,f); hide(o,True,f); CARD=M
    if shot.get('nohead'):
        for n_,o in A['s'].p.parts.items():
            if n_ in('head','legs','feelers','fedora') or n_[:3] in('eye','lid'):
                o.animation_data_clear(); o.hide_render=True
    # ---- the camera
    cam=shot['cam']
    if cam['at']=='card': c=CARD.translation; cam=dict(cam,at=tuple(c+V((-.27,.02,.035))),look=tuple(c+V((0,0,-.008))),focus=tuple(c))
    cd=bpy.data.cameras.new('Cam'); o=new('Cam',cd); sc.camera=o; cd.dof.use_dof=True; cd.dof.aperture_fstop=cam['fstop']; cd.dof.aperture_blades=9; cd.clip_start=.02; cd.sensor_width=36; mv=lambda v:isinstance(v[0],(list,tuple)); mv=lambda v:not callable(v) and isinstance(v[0],(list,tuple)); cv=lambda v,t:V(v(t)) if callable(v) else V(curve(v,t)) if mv(v) else V(v); lq=None; R.locked=not(callable(cam['at']) or callable(cam['look']) or mv(cam['at']) or mv(cam['look']) or 'rattle' in cam or 'roll' in cam or isinstance(cam['lens'],list) or 'shake_at' in cam)
    SHK=[k['t'] for k in shot.get('hit',[])]+list(shot.get('cam',{}).get('shake_at',[])); 
    for f in fr:
        t=T(f); pos,look=cv(cam['at'],t),cv(cam['look'],t); e=sum(math.exp(-(t-b)*9) for b in SHK if t>=b)*cam.get('shake',.018)+(cam['rattle'](t) if 'rattle' in cam else 0); wob=V((math.sin(t*47),math.sin(t*39+1),math.sin(t*53+2)))*e; Pp=pos+wob; fo=cam['focus']; fp=A[fo].mouth(t if not R.locked else shot['s']/2) if isinstance(fo,str) else V(curve(fo,t)) if mv(fo) else V(fo); r=(look+wob*.4-Pp).to_track_quat('-Z','Y'); ro=cam.get('roll'); r=r@Quaternion((0,0,1),math.radians(ro(t) if callable(ro) else curve(ro,t))) if ro else r
        if lq and lq.dot(r)<0: r.negate()
        lq=r.copy(); o.location=Pp; o.rotation_mode='QUATERNION'; o.rotation_quaternion=r; cd.lens=curve(cam['lens'],t) if isinstance(cam['lens'],list) else cam['lens']; cd.keyframe_insert('lens',frame=f); cd.dof.focus_distance=max(.1,(fp-Pp).length)
        for i,p in((o,'location'),(o,'rotation_quaternion'),(cd.dof,'focus_distance')): i.keyframe_insert(p,frame=f)
    for l in shot.get('fill',[]): G.area(*l)
    if 'dim' in shot:                # the lamp is gone, and so is most of the light
        for l in [x for x in bpy.data.objects if x.type=='LIGHT' and x.name[:5]!='Flash']:
            e0=l.data.energy
            for f in fr: l.data.energy=e0*(1 if T(f)<shot['dim'] else .45); l.data.keyframe_insert('energy',frame=f)
    r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=q_['res']; r.use_persistent_data=True; cy=sc.cycles; cy.device='CPU'; cy.samples=q_['spp']; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=3; cy.caustics_reflective=cy.caustics_refractive=False
    if mode!='final': cy.light_sampling_threshold=.05; cy.max_bounces=2; cy.diffuse_bounces=1; cy.use_light_tree=False; cy.adaptive_min_samples=4; cy.denoising_prefilter='FAST'
    if mode=='draft':
        for o in bpy.data.objects:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.render_levels=min(1,m.render_levels)
    r.use_motion_blur=mode!='board' and bool(shot.get('blur')); r.motion_blur_shutter=shot.get('blur') or .35; v=sc.view_settings; v.view_transform='AgX'; v.look='AgX - Medium High Contrast'; v.exposure=shot.get('exposure',EXPO.get(set_,.85)); r.image_settings.file_format='PNG'; r.image_settings.compression=15
    if 'jit' in cam:
        for f in fr: t=T(f); o.location=o.location+V((math.sin(t*91),0,math.sin(t*113+1)))*cam['jit']; o.keyframe_insert('location',frame=f)
    if 'band' in shot or 'police' in shot or 'glow' in shot or 'hatoff' in shot or 's' in A and (A['s'].d.get('gun') or {}).get('load'): shot['anim']=1
    def tick(f): sc.frame_set(f); [x.tick(T(f)) for x in TICK]
    R.go=tick; R.N=NF; R.sc=sc; R.anim='pour' in shot.get('world',{}) or bool(shot.get('hit') or shot.get('anim')) or bool((A['s'].d.get('gun') or {}).get('shots') if 's' in A else 0) or 'dim' in shot or 'beams' in shot or 'ball' in shot or 'rays' in shot or 'charge' in shot; return R
if __name__=='__main__': NS.BUILD[0]=build; NS.main()
