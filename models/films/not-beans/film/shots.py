"""NOT BEANS: the Zebra goes to buy a padlock, and the till says that he is beans. 24 pictures a second, metres and seconds.
Who: z the Zebra, u the Unicorn, b Barb of checkout 1, w the Bean Can Woman, q the Mime (at the self checkout, with invisible shopping).
Sets: front (the checkout; customers at -Y, Barb at +Y), aisle (the bean shelves at y=0), yard (outside his house) and pad (inside it)."""
import math, bpy
from mathutils import Vector, Matrix, Quaternion
from motion import curve, smooth
FPS=24
V=Vector; sin,cos,pi=math.sin,math.cos,math.pi; S=lambda x:smooth(min(1,max(0,x))); Tr=Matrix.Translation; Ro=lambda a,x:Matrix.Rotation(math.radians(a),4,x)
def ev(v,t): return v(t) if callable(v) else curve(v,t) if isinstance(v[0],(list,tuple)) else v
def H(at,dir=(0,1,.2),palm=(-1,0,0),grip=20,w=1.,pole=(.7,-.3,-.8),**k): return dict(at=at,dir=dir,palm=palm,grip=grip,w=w,pole=pole,**k)
def hands(**Q):
    """R and L hands. A place is (out to his side, forward, up) from the chest, or in the room with world=1"""
    def go(t,a):
        W=a.world(t); M=W.to_3x3(); P0=a.solve(t)[1]['Hips']-a.head['Hips']; c=a.head['Spine2']+V((P0.x,P0.y,0)); o={}; q=getattr(a.p,'TALL',1.)
        for n,h in Q.items():
            sx=1 if n=='L' else -1; f=lambda v:V((sx*v[0],-v[1],v[2])); g=lambda x:x if not callable(x) and not isinstance(x,list) else ev(x,t); at=ev(h['at'],t)
            o['Left' if n=='L' else 'Right']=dict(at=V(at) if h.get('world') else W@(c+f(at)*q),dir=(V(ev(h['dir'],t)) if h.get('world') else M@f(ev(h['dir'],t))),palm=(V(ev(h['palm'],t)) if h.get('world') else M@f(ev(h['palm'],t))),pole=M@f(h['pole']),grip=g(h['grip']),w=g(h['w']))
        return o
    return go
sway=lambda a,p=0.:(lambda t:(1.5+a*sin(t*1.7+p),a*1.2*sin(t*1.1+p)))
def blend(*k):
    def go(t):
        p=V(k[0][1])
        for t1,q in k[1:]: p=p.lerp(V(q),S((t-t1)/.28))
        return p,.85
    return go
to=lambda p,w=.85:(lambda t:(V(p),w))
CANE=H([.27,.20,-.38],(-.05,1,-.12),(-1,0,0),72); CANEUP=H([.25,.30,-.05],(-.05,1,.1),(-1,0,0),72)
DOWN=H([.27,.03,-.50],(.0,.12,-1),(-1,.1,0),30); HIP=H([.30,.05,-.31],(-.65,.55,-.45),(-.4,-.2,-.6),38); CHEST=H([.02,.30,-.06],(-.9,.25,.25),(0,-1,0),10); OPEN=H([.40,.30,-.10],(.55,.75,.25),(-.2,.1,1),14)
STIFF=hands(R=H([.235,.05,-.44],(0,.55,-.9),(-1,.1,0),72),L=H([.235,.02,-.50],(0,.08,-1),(-1,.1,0),6))
STAND=hands(R=CANE,L=HIP); STAND2=hands(R=CANE,L=DOWN); HEART=lambda t0:hands(R=CANE,L=H([[t0,[.30,.05,-.31]],[t0+.4,[.03,.31,-.06]]],[[t0,[-.65,.55,-.45]],[t0+.4,[-.9,.25,.25]]],[[t0,[-.4,-.2,-.6]],[t0+.4,[0,-1,0]]],[[t0,38],[t0+.4,10]]))
def Z(at_,yaw_,p=0.,**k): d=dict(clip='77_02',t0=1.+p*2,time=.32,at=at_,yaw=yaw_,lean=sway(.8,p),hands=STAND,face={},pin=True); d.update(k); d['pin']=k.get('pin','clip' not in k or None) or None; return {a:b for a,b in d.items() if b is not None}
def Cam(at,look,lens,focus,fstop=6.,**k): return dict(at=at,look=look,lens=lens,focus=focus,fstop=fstop,**k)
SCARED={'shock':[[0,1]],'perk':[[0,1]],'lid':[[0,0]]}
# ---------------------------------------------------------------- places
ZX=.30; ZP=(ZX,-.60); BP=(.42,1.24); ZE=V((ZX,-.55,1.90)); BE=V((.42,1.15,1.53)); LK=V((.35,.33,.905))
zc=lambda p=0.,**k:Z(ZP,180,p,**{**dict(look=to(BE)),**k})
WORK=hands(R=H([-.02,.42,1.02],(0,-1,-.15),(0,.1,-1),18,world=1),L=H([.72,.42,1.0],(0,-1,-.1),(0,.1,-1),14,world=1))
def Bb(p=0.,**k): return {**dict(clip='77_02',t0=2.4+p,time=.35,at=BP,yaw=0,look=to(ZE),hands=WORK,lean=lambda t:(5,0),pin=True,face={'lid':[[0,.12]]}),**k}
def mime(**k):
    """he buys things that are not there, one after the other"""
    def R(t): u=(t/1.5)%1; return (-2.95+.75*S(u/.55)-.75*S((u-.7)/.25),3.52,1.02+.10*sin(min(1,u/.55)*pi))
    return {**dict(clip='77_02',t0=4.,time=.5,at=(-2.55,2.72),yaw=180,look=lambda t:(V((R(t)[0],3.5,1.0)),.9),lean=lambda t:(9,0),pin=True,hands=hands(R=H(lambda t:(R(t)[0]+.10,R(t)[1]-.12,R(t)[2]),(0,1,.1),(-1,0,0),34,world=1),L=H(lambda t:(R(t)[0]-.10,R(t)[1]-.12,R(t)[2]),(0,1,.1),(1,0,0),34,world=1))),**k}
SL=(0.,.28); SZ=.16; SE=V((0,.2,2.08))       # his place on the shelf
zs=lambda p=0.,**k:Z(SL,0,p,**{**dict(z=SZ,hands=STIFF,look=to((0,-6,2.05)),lean=lambda t:(0,0)),**k})
# ---------------------------------------------------------------- things that happen
def prop(make,M,k=None):
    """something in the room: make() builds it, M(t) says where it is, k(t) whether it is there"""
    def go(R):
        o=make(); o=o[0] if isinstance(o,tuple) else o
        for f in R.fr:
            R.key(o,M(R.T(f)),f)
            if k: [R.hide(q,k(R.T(f)),f) for q in (o,*o.children_recursive)]
        return o
    return go
def held(make,who='b',S_='Right',off=Matrix(),k=None):
    def go(R): return prop(make,lambda t:R.A[who].grip(S_,t)@off,k)(R)
    return go
def lock(p,turn=0.):
    def mk(): import market as M; return M.padlock(1.7)
    return prop(mk,lambda t:Tr(V(ev(p,t)))@Ro(ev(turn,t) if callable(turn) else turn,'Z'))
def screen(*ks):
    def go(R):
        for f in R.fr: t=R.T(f); R.S['till'].show([k for t0,k in ks if t>=t0-1e-6 or t0==0][-1],f,R.hide)
    return go
def flash(at,look,times,w=60,size=.05):
    """the red light of a scanner on somebody"""
    def go(R):
        import bpy, base
        l=bpy.data.lights.new('scan','AREA'); l.shape='RECTANGLE'; l.size=size*8; l.size_y=size; l.spread=math.radians(35); l.color=(1,.03,.02); o=base.link(bpy.data.objects.new('scan',l)); o.location=at; o.rotation_euler=(V(look)-V(at)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
        for f in R.fr: t=R.T(f); l.energy=w*max([0.]+[1. if 0<=t-b<.10 else max(0,1-(t-b-.10)/.18) if t>=b else .18*S((t-b+.7)/.3) for b in times]); l.keyframe_insert('energy',frame=f)
    return go
def alarm(t0,w=90):
    def go(R):
        import bpy, base
        n=R.S['alarm'].node_tree.nodes['Principled BSDF']; n.inputs['Emission Color'].default_value=(1,.03,.02,1); R.S['alarm'].cycles.emission_sampling='NONE'; L=[]
        for x in(-3.1,-1.1): l=bpy.data.lights.new('al','POINT'); l.color=(1,.04,.02); l.shadow_soft_size=.1; o=base.link(bpy.data.objects.new('al',l)); o.location=(x,-4.6,2.0); L.append(l)
        for f in R.fr:
            t=R.T(f); on=(.5+.5*sin((t-t0)*2*pi*2.4-pi/2))**.6 if t>=t0 else 0; e=n.inputs['Emission Strength']; e.default_value=14*on; e.keyframe_insert('default_value',frame=f)
            for l in L: l.energy=w*on; l.keyframe_insert('energy',frame=f)
    return go
def lampsoff(ts,night=.10):
    """the four lots of lamps go off one after the other"""
    def go(R):
        L=R.S['lamps']; W=R.S['world']; e0=[l.energy for _,l,_,_ in L]; b=W.inputs[1]; c=W.inputs[0]
        for f in R.fr:
            t=R.T(f); left=0
            for (m,l,i,j),e in zip(L,e0):
                on=t<ts[i]; left+=on; l.energy=e if on else 0.; l.keyframe_insert('energy',frame=f); q=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; m['e']=m.get('e',q.default_value); q.default_value=m['e'] if on else .02; q.keyframe_insert('default_value',frame=f)
            u=left/len(L); b.default_value=night+(.27-night)*u; b.keyframe_insert('default_value',frame=f); c.default_value=(.35+.65*u,.47+.5*u,.95,1); c.keyframe_insert('default_value',frame=f)
    return go
def rugup(t0,d=.75):
    """the Bean Can Woman's rug goes up in front of his eyes. It hangs from her two hands"""
    def go(R):
        import bpy, base, market as M, numpy as np
        nx,nz=30,30; P=[((i/nx-.5)*1.7,.05*sin(i*.75)*(1-j/nz)*.8,-1.75*(1-j/nz)) for j in range(nz+1) for i in range(nx+1)]; F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]; o=base.mesh('rug',P,F,M.rug()); uv=o.data.uv_layers.new()
        for l in o.data.loops: j,i=divmod(l.vertex_index,nx+1); uv.data[l.index].uv=(i/nx,j/nz)
        for f in R.fr: R.key(o,Tr((0,-.65,RUGZ(R.T(f),t0,d))),f)
    return go
RUGZ=lambda t,t0,d=.75:1.02+1.62*S((t-t0)/d)
def moon(R):
    import gear as G; G.area((-2.4,-3.0,3.4),(0,.2,1.7),1.0,60,(.45,.60,1.)); G.area((2.2,-2.2,2.6),(0,.2,1.9),.8,14,(1,.62,.35))
def ghosted(M,k=None):
    def mk(): import market as Mk; return Mk.ghost(2.12)
    return prop(mk,M,k)
def openr(M,spin=0.):
    def go(R):
        import market as Mk; e,w=Mk.opener(); e.scale=(1.25,)*3
        for f in R.fr:
            m=M(R.T(f)); l,r,_=m.decompose(); e.location=l; e.rotation_mode='QUATERNION'; e.rotation_quaternion=r; e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_quaternion',frame=f)
    return go
def whirr(ts):
    """the opener in the unicorn's teeth runs"""
    def go(R):
        w=next(c for c in R.item.children if c.name.startswith('wheel')); a=0.
        for f in R.fr: t=R.T(f); on=any(x<=t<y for x,y in ts); w.rotation_euler=(0,(t*11 if on else 0),0); w.keyframe_insert('rotation_euler',frame=f)
    return go
# ---------------------------------------------------------------- the unicorn
def Us(at,hd,neck=14,head=6,yaw=0,lift=0,bob=0.,**k):
    """standing (or sliding along with its legs out of the picture, bob = how much it nods as it steps)"""
    def fn(t):
        import unicorn as U
        g=lambda v:ev(v,t) if callable(v) or isinstance(v,list) else v; b=g(bob); p=U.grounded(U.stand(g(neck)+1.2*sin(t*1.4)+5*b*sin(t*2*pi*1.7),g(head),g(yaw),g(lift))); x,y=ev(at,t) if callable(at) else at; return p,(x,y,.018*b*abs(sin(t*pi*3.4))),g(hd),b*1.2
    return dict(fn=fn,**k)
RY=-7.4; GX=lambda t,x0:x0+10.4*t
def Ug(x0,**k):
    def fn(t):
        import unicorn as U; return U.gallop(t/.50),(GX(t,x0),RY,-.14),90,10.4
    return dict(fn=fn,**k)
def bagride(x0,down=.12):
    """he stands in a paper bag on its back"""
    fn=Ug(x0)['fn']; import functools
    def ride(t):
        from film import trunk
        M=trunk(fn,t); q=(M.to_quaternion()@Quaternion((0,0,1),0)).normalized(); return M,q
    def bag(R):
        import market as Mk; b=Mk.paperbag(.92,.78,1.05)
        for f in R.fr: M,q=ride(R.T(f)); R.key(b,Tr(M.translation+V((0,0,-.12)))@Quaternion(V((0,1,0)),-.35*(q.to_euler().y)).to_matrix().to_4x4(),f)
    def fl(t): M,q=ride(t); p=M.translation; return V((p.x,p.y,p.z+.02-down+.03*sin(t*4*pi))),Quaternion((0,1,0),.05*sin(t*4*pi+.6))
    return bag,fl
_bag,_fl=bagride(-15.); _bag2,_fl2=bagride(-13.)
JOY={'smile':[[0,1.15]],'lid':[[0,.25]],'perk':[[0,.7]]}
SHOTS=[
 dict(id='S01',set='front',st=dict(scr='idle'),s=4.0,board=[2.9],name='One padlock',size='Wide',title=1,what='Mane Street Market. The Zebra walks up to checkout 1. Behind him the Mime is scanning groceries that nobody can see.',belt=lambda t:.12*t,do=[lock(lambda t:(-1.35+.12*t,.33,.90))],
  z=Z((-3.75,-.74),90,clip='91_12',walk=(5.3,8.3),t0=4.6,time=.95,travel=(5.3,8.3),hands=hands(R=H([.30,.24,-.36],(-.05,1,-.12),(-1,0,0),72)),face={'smile':[[0,.6]],'lid':[[0,.55]]},look=lambda t:(V((2,-1.4,1.8)).lerp(BE,S((t-2.4)/.6)),.8)),b=Bb(look=lambda t:(V((-.8,.2,1.1)).lerp(ZE,S((t-3.)/.5)),.8)),q=mime(),cam=Cam(lambda t:(-1.75+.25*S(t/4),-3.95,1.72),(-.42,.5,1.42),25,(-.4,0,1.4),9.)),
 dict(id='S02',set='front',st=dict(scr='idle'),s=2.6,board=[1.2],name="It's for my house",size='Low angle',vo=[('z01',.55)],what='A padlock on the belt, and him above it. "It\'s for my house."',belt=lambda t:.10*t,do=[lock(lambda t:(-.42+.10*t,.36,.90),180)],z=zc(.2,at=(-.10,-.60),look=to((.35,1.2,1.5)),face={'smile':[[0,.7]],'lid':[[0,.55]]},blinks=[2.2]),cam=Cam((-.22,1.12,1.06),(-.20,-.20,1.44),23,'z',11.)),
 dict(id='S03',set='front',st=dict(scr=('idle','lock')),s=2.7,board=[1.5],name='Six fifty',size='Over the shoulder',vo=[('b01',1.15)],beep=[.85],what='Barb has worked here a long time. BEEP. "Six fifty."',do=[screen((0,'idle'),(.85,'lock')),lock([[0,[-.15,.36,.90]],[.35,[-.10,.36,1.0]],[.85,[.36,.36,.98]],[1.4,[.75,.40,.90]]])],z=zc(.4,hands=STAND2),b=Bb(look=lambda t:(V((.2,.3,1.)).lerp(ZE,S((t-1.0)/.3)),.85),hands=hands(R=H([[0,[-.15,.52,1.02]],[.35,[-.10,.52,1.10]],[.85,[.36,.52,1.08]],[1.4,[.60,.56,1.02]]],(0,-1,-.35),(.2,.2,-1),40,world=1),L=H([.80,.46,1.0],(0,-1,-.1),(0,.1,-1),14,world=1))),cam=Cam((-.80,-1.42,1.86),(.36,.95,1.36),32,'b',6.)),
 dict(id='S04',set='front',st=dict(scr='lock'),s=3.4,board=[2.4],name='Somebody could be in my house',size='Medium close',vo=[('z02',.35)],beep=[2.75],what='He leans in to tell her why. "Somebody could be in my house." His stripes go across the scanner. BEEP.',do=[flash((.35,.33,.93),(.28,-.10,1.6),[2.75],30,.03)],z=zc(.1,look=to((.45,1.3,1.45)),lean=lambda t:(6+26*S(t/.8)+3*S((t-2.)/.6),0),hands=hands(R=CANE,L=H([.34,.12,-.24],(.3,.9,-.3),(0,0,-1),12)),face={'frown':[[0,.4]],'lid':[[0,.1]],'perk':[[0,.8]]},blinks=[1.7]),cam=Cam((-.42,1.12,1.40),(.33,-.14,1.50),27,'z',6.)),
 dict(id='S05',set='front',st=dict(scr=('lock','beans')),s=1.7,board=[1.0],name='Beans, one ninety nine',size='Insert',what='The screen: PADLOCK 6.50. BEANS 1.99.',do=[screen((0,'lock'),(.25,'beans'))],cam=Cam((.93,.0,1.60),(1.02,.68,1.55),34,(1.02,.66,1.55),9.)),
 dict(id='S06',set='front',st=dict(scr='beans'),s=2.9,board=[.7,2.0],name='What beans?',size='Two shot',vo=[('b02',.2),('z03',1.45)],what='"And the beans." "What beans?"',z=zc(.5,lean=lambda t:(12-8*S((t-.9)/.4),0),face={'lid':[[0,.35],[1.2,.05]],'perk':[[1.1,0],[1.3,1]]},blinks=[.6]),b=Bb(.4),cam=Cam((-1.95,.30,1.66),(.36,.30,1.60),37,'z',7.)),
 dict(id='S07',set='front',st=dict(scr='beans'),s=2.5,board=[1.3],name="I'm not beans",size='Close-up',vo=[('z04',.7)],what='He looks at the cans. The cans have his stripes. He is offended. "I\'m not beans."',z=zc(.8,look=lambda t:(V((2.6,-1.2,1.3)).lerp(V((.38,.95,1.70)),S((t-.5)/.25)),.85),face={'slip':[[0,0],[.45,1]],'lid':[[0,.1]],'frown':[[.4,.2],[.8,.7]]},blinks=[.25]),cam=Cam((.33,.95,1.66),(.50,-.60,1.74),30,'z',9.)),
 dict(id='S08',set='front',st=dict(scr='beans'),s=2.1,board=[.75],name='Beans',size='His view',vo=[('b03',1.0)],beep=[.65],what='She checks him with the hand scanner. BEEP. "Beans."',do=[held(lambda:__import__('cast3').scangun()),flash((.36,.30,1.55),(.25,-.6,1.75),[.65],10,.03)],b=Bb(.2,look=to((.28,-.3,1.75)),hands=hands(R=H([[0,[.10,.62,1.20]],[.45,[.29,.50,1.50]],[1.2,[.29,.52,1.48]],[1.6,[.12,.60,1.32]]],(0,-1,.18),(1,0,0),62,world=1),L=H([.80,.46,1.0],(0,-1,-.1),(0,.1,-1),14,world=1))),cam=Cam((.27,-.38,1.72),(.40,.95,1.50),25,'b',9.)),
 dict(id='S09',set='front',st=dict(scr='beans'),s=2.5,board=[1.2],name='Do I look like beans?',size='Low angle',vo=[('z05',.35)],what='"Do I look like beans?"',z=zc(.3,look=to((.42,1.3,1.5)),hands=hands(R=H([.42,.24,-.16],(.25,1,.05),(-1,0,0),72),L=OPEN),face={'lid':[[0,.05]],'frown':[[0,.5]],'perk':[[0,.8]]},blinks=[2.2]),cam=Cam((.02,.86,1.08),(.32,-.55,1.62),24,'z',9.)),
 dict(id='S10',set='front',st=dict(scr='beans'),s=2.1,board=[1.35],name='She checks',size='Close-up',what='She holds up a can next to his face. She looks from one to the other for some time.',do=[held(lambda:__import__('market').can((0,0,0),90,1.),'b','Left',Tr((0,-.035,-.13)))],z=zc(.6,at=(.18,-.42),look=lambda t:(V((.42,1.3,1.6)).lerp(V((.62,.35,1.72)),S((t-1.0)/.2)),.8),hands=STAND2,face={'lid':[[0,.1]],'frown':[[0,.5]]},blinks=[1.75]),b=Bb(.1,at=(.70,1.02),lean=lambda t:(10,0),hands=hands(L=H([[0,[.80,.50,1.25]],[.5,[.56,.42,1.62]]],(-.15,-1,.25),(-.9,.2,.0),58,world=1),R=H([.62,.5,1.0],(0,-1,-.1),(0,.1,-1),14,world=1))),cam=Cam((.24,1.12,1.70),(.36,-.45,1.77),33,'z',9.)),
 dict(id='S11',set='front',st=dict(scr='beans'),s=2.5,board=[1.2],name='Try my good side',size='Close-up',vo=[('z06',.35)],beep=[1.95],what='He gives her his profile. "Try my good side." BEEP.',do=[flash((.1,.5,1.6),(.3,-.6,1.8),[1.95],16)],z=zc(.4,yaw=235,look=lambda t:(V((-3.5,-.4,2.05)),.95),hands=STAND,face={'smile':[[0,.6]],'lid':[[0,.6]]},blinks=[]),cam=Cam((.22,.92,1.74),(.24,-.60,1.80),42,'z',6.)),
 dict(id='S12',set='front',st=dict(scr=('beans','paper')),s=1.7,board=[.8],name='Toilet paper',size='Insert',vo=[('b04',.35)],what='TOILET PAPER 8.99. "Toilet paper."',do=[screen((0,'beans'),(.12,'paper'))],cam=Cam((1.25,-.15,1.42),(1.02,.68,1.55),36,(1.02,.66,1.55),9.)),
 dict(id='S13',set='front',st=dict(scr='beans'),s=3.0,board=[.9],name='The other side',size='Close-up',vo=[('z07',.2),('b05',1.95)],beep=[1.6],what='"The other side." BEEP. "Still beans."',do=[flash((.5,.5,1.6),(.3,-.6,1.8),[1.6],16)],z=zc(.7,yaw=125,look=lambda t:(V((3.8,-.4,2.05)).lerp(V((.4,1.2,1.6)),S((t-2.25)/.25)),.95),hands=STAND,face={'smile':[[0,.6],[2.2,.6],[2.4,-.1]],'lid':[[0,.6],[2.2,.6],[2.35,.1]]},blinks=[2.3]),cam=Cam((.30,.92,1.74),(.30,-.60,1.80),42,'z',6.)),
 dict(id='S14',set='front',st=dict(scr='beans'),s=4.0,board=[.9,2.7],name="I'm not paying for me",size='Medium wide',vo=[('b06',.25),('z08',1.95)],what='"It\'s one ninety-nine." He has his pride. "I\'m not paying for me."',z=zc(.1,yaw=180,lean=lambda t:(2-5*S((t-1.8)/.4),0),hands=hands(R=CANE,L=H([[1.7,[.30,.05,-.31]],[2.1,[.03,.31,-.06]]],[[1.7,[-.65,.55,-.45]],[2.1,[-.9,.25,.25]]],[[1.7,[-.4,-.2,-.6]],[2.1,[0,-1,0]]],[[1.7,38],[2.1,10]])),face={'lid':[[0,.1],[1.8,.3]],'frown':[[0,.5]]},blinks=[1.5]),b=Bb(.7),cam=Cam((-.06,2.05,1.72),(.24,-.5,1.64),33,'z',8.)),
 dict(id='S15',set='front',st=dict(scr='beans'),s=2.6,board=[1.2],name='He goes home',size='Low angle',vo=[('z09',.3)],what='He leaves without the padlock. "I\'m going to my house."',z=Z((-.05,-1.1),-27,clip='91_12',walk=(5.3,8.3),t0=4.6,time=1.15,travel=(5.3,8.3),hands=hands(R=H([.30,.24,-.36],(-.05,1,-.12),(-1,0,0),72)),face={'lid':[[0,.65]],'smile':[[0,.2]]},look=lambda t:(V((-2.4,-7,2.3)),.8)),b=Bb(.3,look=to((-.8,-2.4,1.8))),cam=Cam((-2.15,-5.0,1.02),lambda t:(-.55,-1.3,1.36+.62*S((t-.9)/1.3)),27,'z',9.)),
 dict(id='S16',set='front',st=dict(scr='beans'),s=2.8,board=[1.7],name='The doors know',size='From outside',alarm=1.0,thud=[1.42],what='The posts by the door go off. The doors shut on his nose.',doors=lambda t:1-S((t-1.02)/.34),do=[alarm(1.0)],z=Z((-1.52,-3.45),0,clip='91_12',walk=(5.0,6.4),t0=5.0,time=[[0,5.0],[1.35,6.35],[1.5,6.42],[2.8,6.5]],travel=(5.3,8.3),lean=lambda t:(2+7*S((t-1.32)/.1)-4*S((t-1.45)/.3),0),hands=hands(R=H([.30,.24,-.36],(-.05,1,-.12),(-1,0,0),72)),face={'lid':[[0,.6],[1.0,.6],[1.12,0]],'shock':[[1.0,0],[1.15,1]],'perk':[[1.0,0],[1.1,1]],'eyes_left':[[1.75,0],[1.85,1],[2.2,1],[2.3,0]],'eyes_right':[[2.3,0],[2.4,1]]},look=lambda t:(V((-1.52,-9,1.9)),.85),blinks=[1.42]),cam=Cam((-1.30,-8.0,1.55),(-1.66,-5.2,1.60),38,'z',9.)),
 dict(id='S17',set='front',st=dict(scr='beans'),s=2.3,board=[1.0],name='Beans, at the door',size='Close-up',vo=[('b07',.45)],alarm=0.,what='Barb does not look up. "Beans, at the door."',do=['mic',flash((-.6,-.6,2.2),(.4,1.2,1.5),[.1,.52,.94,1.36,1.78,2.2],26,.3)],b=Bb(.5,look=to((.35,.55,1.20)),lean=lambda t:(9,0),face={'lid':[[0,.35]]},blinks=[1.95],hands=hands(R=H([.30,.52,.96],(.1,-1,-.2),(0,.1,-1),20,world=1),L=H([.80,.46,1.0],(0,-1,-.1),(0,.1,-1),14,world=1))),cam=Cam((.02,-.05,1.42),(.40,1.15,1.46),36,'b',5.)),
 # ---- on the shelf
 dict(id='S18',set='aisle',s=3.4,board=[1.6],name='Aisle 4',size='Wide',what='He is on the bean shelf. The label says BEANS 1.99. He stands very straight. Nobody says anything.',z=zs(face={'lid':[[0,.05]],'eyes_left':[[1.5,0],[1.6,1],[2.0,1],[2.1,0]],'eyes_right':[[2.2,0],[2.3,1],[2.7,1],[2.8,0]]},blinks=[1.2,3.0]),cam=Cam((0,-3.75,1.36),(0,.1,1.36),29,'z',9.)),
 dict(id='S19',set='aisle',s=2.8,board=[1.3],name='This is not my house',size='Close-up',vo=[('z10',.4)],what='"This is not my house."',z=zs(.2,look=blend((0,(.5,-4,2.05)),(.25,(-.9,-1.6,2.05))),face={'frown':[[0,.6]],'lid':[[0,.12]],'slip':[[0,.3]]},blinks=[2.45]),cam=Cam((-.72,-1.05,2.0),(.05,.24,2.03),40,'z',6.)),
 dict(id='S20',set='aisle',s=3.6,board=[2.3],name='The Bean Can Woman',size='Medium',vo=[('w01',1.65)],what='The Bean Can Woman slides up. She looks along four metres of beans. "There\'s no beans here."',w=dict(clip='77_02',t0=2.,time=.4,at=(-.62,-1.05),yaw=150,slide=lambda t:(-2.3*(1-S(t/1.05)),0,.10*sin(min(1,t/1.05)*pi)*(1 if t<1.05 else 0)-.05*math.exp(-max(0,t-1.05)*5)*sin(max(0,t-1.05)*16)*(t>1.05)),look=blend((0,(.9,.2,1.6)),(1.15,(-.9,.3,1.9)),(1.5,(1.6,.3,1.5)),(2.9,(.3,.3,2.1))),pin=True,hands=hands(R=H([.30,.24,-.30],(-.3,1,-.1),(-.5,.1,-1),16),L=H([.30,.24,-.30],(-.3,1,-.1),(-.5,.1,-1),16)),face={'lid':[[0,.05]]},blinks=[1.45,3.2]),cam=Cam((1.0,.02,1.42),(-.55,-1.10,.98),24,'w',9.)),
 dict(id='S21',set='aisle',s=1.8,board=[.8],name='Thank you',size='Close-up',vo=[('z11',.35)],what='Somebody sees him. "Thank you!"',z=zs(.5,look=to((-.6,-1.3,1.6)),hands=hands(R=H([.235,.05,-.44],(0,.55,-.9),(-1,.1,0),72),L=H([[.1,[.235,.02,-.50]],[.5,[.05,.30,-.05]]],[[.1,[0,.08,-1]],[.5,[-.9,.25,.25]]],[[.1,[-1,.1,0]],[.5,[0,-1,0]]],8)),lean=lambda t:(7*S(t/.3),0),face=JOY,blinks=[1.5]),cam=Cam((.34,-1.12,1.80),(-.02,.12,1.98),35,'z',6.)),
 dict(id='S22',set='aisle',s=2.6,board=[.7,1.35],name='No beans',size='His view',vo=[('w02',.2)],what='"No beans." She holds a rug up to him. She holds it higher. It goes dark.',do=[rugup(1.05)],w=dict(clip='77_02',t0=3.,time=.4,at=(0,-1.02),yaw=180,look=to((0,.1,2.02)),pin=True,hands=hands(R=H(lambda t:(.42,-.80,RUGZ(t,1.05)-.02),(0,.5,1),(0,1,-.3),40,world=1),L=H(lambda t:(-.42,-.80,RUGZ(t,1.05)-.02),(0,.5,1),(0,1,-.3),40,world=1)),face={'smile':[[0,.35]]},blinks=[.95]),cam=Cam((0,.0,2.04),(0,-.92,1.52),24,'w',9.)),
 dict(id='S23',set='aisle',s=3.2,board=[1.8],name="Excuse me, ma'am?",size='Medium wide',vo=[('z12',1.0)],what='The rug, on the shelf. "Excuse me, ma\'am?"',do=[ghosted(lambda t:Tr((.02*sin(t*9)*(1 if .9<t<2.8 else 0),.17,SZ))@Ro(4*sin(t*7)*(1 if .95<t<2.8 else 0),'Z')),'caneout'],w=dict(clip='77_02',t0=4.,time=.4,at=(.55,-1.15),yaw=95,slide=lambda t:(3.2*S((t-.05)/1.5)**1.3,0,-.09*sin(min(1,t/1.5)*pi)),look=to((6,-1.1,1.6)),pin=True,hands=hands(R=H([.30,.24,-.30],(-.3,1,-.1),(-.5,.1,-1),16),L=H([.30,.24,-.30],(-.3,1,-.1),(-.5,.1,-1),16)),face={'smile':[[0,.5]]}),cam=Cam((-.95,-3.3,1.32),(.06,.0,1.34),30,(0,0,1.3),9.)),
 dict(id='S24',set='aisle',st=dict(tag='cut'),s=2.7,board=[1.6],name='Reduced',size='Insert',vo=[('b08',1.55)],what='The rug is pulled away. A price gun goes CLACK. "Reduced." He is .49 now.',click=[1.15],do=[ghosted(lambda t:Tr((2.6*S((t-.12)/.42),.05-.35*S((t-.12)/.42),SZ))@Ro(30*S((t-.12)/.4),'Y'),lambda t:t<.6),'sticker',held(lambda:__import__('cast3').pricegun(),'b','Right')],z=zs(.4,look=to((0,-3,1.)),face={}),b=dict(clip='77_02',t0=3.,time=.3,at=(.92,-.52),yaw=250,z=-1.0,look=to((0,0,.1)),pin=True,plant=False,floor=False,hands=hands(R=H([[.55,[.75,-.42,.30]],[1.10,[.27,-.30,.13]],[1.18,[.27,-.285,.13]],[1.35,[.30,-.33,.15]],[1.9,[.85,-.45,.30]]],(-.35,1,.0),(-1,-.3,0),62,world=1))),cam=Cam((-.16,-1.10,.44),(.02,.0,.20),35,(0,0,.12),11.)),
 dict(id='S25',set='aisle',st=dict(tag='cut'),s=2.9,board=[1.7],name='Forty-nine cents?!',size='Low angle',vo=[('z13',.95)],what='He bends down to read it. This is worse. "Forty-nine cents?!"',z=zs(.1,look=lambda t:(V((0,-3,1.6)).lerp(V((.10,-.25,.12)),S(t/.5)),1.),lean=lambda t:(88*S((t-.05)/.65),0),face={'lid':[[0,.1],[.7,0]],'shock':[[.7,0],[.9,1]],'perk':[[.7,0],[.9,1]],'slip':[[.5,0],[.8,.8]]},blinks=[.55]),cam=Cam((.42,-1.38,.30),(-.02,-.25,.98),23,'z',9.)),
 dict(id='S26',set='aisle',st=dict(tag='cut'),s=4.2,board=[1.5,3.6],name='Closing time',size='Wide',clunk=[1.2,1.95,2.7,3.4],what='Closing time. The Mime goes home with two heavy bags of nothing. The lights go off, one row after another.',do=[lampsoff([3.4,2.7,1.95,1.2])],z=zs(.6,look=to((-3,-3,1.9)),face={'lid':[[0,.1]]}),q=dict(clip='91_12',walk=(5.3,8.3),t0=4.6,time=.85,at=(1.0,-2.5),yaw=-90,travel=(5.3,8.3),lean=lambda t:(17,6*sin(t*5)),look=to((-8,-2.4,1.2)),hands=hands(R=H([.40,.10,-.40],(.1,.2,-1),(-1,.1,0),80),L=H([.40,.10,-.40],(.1,.2,-1),(-1,.1,0),80))),cam=Cam((-4.3,-3.05,1.52),(.45,-.75,1.42),25,(0,-.5,1.5),9.)),
 dict(id='S27',set='aisle',st=dict(tag='cut',day=.0,on=[0,0,0,0]),s=4.2,board=[1.8],name="Nobody's in my house",size='Close-up',vo=[('z14',1.0)],what='Dark. He thinks about home. For once it isn\'t good news. "Nobody\'s in my house."',do=[moon],fill=7,fillc=(.6,.7,1),z=zs(.3,look=blend((0,(-.8,-3,1.5)),(3.2,(-.9,-2.4,1.1))),lean=lambda t:(3+3*S((t-2.8)/1.),0),face={'lid':[[0,.30],[3.2,.30],[3.7,.55]],'frown':[[0,.5]],'smile':[[0,-.35]],'flat':[[0,.7]]},blinks=[.7,3.0]),cam=Cam(lambda t:(-.44+.05*t/4,-1.02+.10*t/4,1.94),(-.02,.24,1.91),42,'z',4.)),
 dict(id='S28',set='aisle',st=dict(tag='cut',day=.0,on=[0,0,0,0]),s=4.0,board=[1.2,3.2],name='Hoofs',size='Medium',hoof=[.2,.52,.84,1.16,1.48,1.8,2.12],what='Hoofs in the dark. A horn comes round the end of the shelf, then the Unicorn, with a hundred dollars in its teeth.',do=[moon],fill=8,fillc=(.7,.78,1),z=zs(.7,look=lambda t:(V((-.9,-2.6,1.2)).lerp(V((1.0,-.7,1.95)),S((t-.6)/.3)),.9),lean=lambda t:(5,0),face={'lid':[[0,.45],[.6,.45],[.75,0]],'perk':[[.4,0],[.6,1]],'shock':[[1.4,0],[1.7,.7]]},blinks=[.4,2.6]),
  u=Us(lambda t:(3.55-1.55*S(t/2.2)-.15*S((t-1.9)/.5),-.78),-90,bob=[[0,1],[1.8,1],[2.4,0]],yaw=[[2.3,0],[2.9,-22]],mouth='bill',mid=.20,mx=90,off=(0,-.01,-.075)),cam=Cam((-.95,-2.55,1.98),(.36,-.05,1.95),30,'z',9.)),
 dict(id='S29',set='aisle',st=dict(tag='cut',day=.0,on=[0,0,0,0]),s=3.4,board=[.8,2.4],name='It compares',size='Close-up',what='It looks at a can. It looks at him. It takes its time.',do=[moon],fill=9,fillc=(.7,.78,1),z=zs(.2,look=to((.5,-.7,1.9)),lean=lambda t:(3,0),face={'lid':[[0,.05]],'perk':[[0,1]]}),u=Us((1.62,-.92),-80,neck=[[0,8],[1.4,8],[1.8,20]],yaw=[[0,-52],[1.4,-52],[1.85,-24],[2.7,-24]],mouth='bill',mid=.20,mx=90,off=(0,-.01,-.075)),cam=Cam((-.62,-1.72,1.92),(.62,-.55,1.88),33,'u',7.)),
 dict(id='S30',set='aisle',st=dict(tag='cut',day=.0,on=[0,0,0,0]),s=2.9,board=[1.7],name="I'm beans",size='Close-up',vo=[('z15',1.1)],what='He thinks it over. He stands up as straight as a can. "I\'m beans."',do=[moon],fill=5,fillc=(.7,.78,1),z=zs(.5,look=lambda t:(V((.6,-.8,1.8)).lerp(V((.25,-6,2.05)),S((t-.65)/.25)),.9),lean=lambda t:(7-8*S((t-.6)/.25),0),face={'lid':[[0,.1],[.5,.3],[.8,.0]],'smile':[[0,0],[1.9,0],[2.4,.7]],'perk':[[.6,0],[.8,1]],'slip':[[.0,.6],[.75,0]]},blinks=[.45,2.6]),cam=Cam((.28,-1.0,2.06),(0,.24,2.03),40,'z',5.)),
 # ---- sold
 dict(id='S31',set='front',st=dict(scr=('lock','cheap'),night=True),s=3.7,board=[2.2],name='Forty-nine cents',size='Wide',vo=[('b09',2.2)],beep=[1.9],what='He rides the belt, standing straight. A can opener rides behind him. BEEP. "Forty-nine cents."',belt=lambda t:.42*min(t,1.85),do=['nolockscreen',flash((.35,.33,.93),(-.1,.33,1.8),[1.9],40,.03),openr(lambda t:Tr((-1.95+.42*min(t,1.85),.33,.955)))],z=Z((-1.02,.33),20,.3,z=.90,root=lambda t:(0,0,0),fling=lambda t:(V((.42*min(t,1.85),0,0)),Quaternion((0,1,0),-.045*sin(min(1,max(0,t-1.85)/.5)*pi)+.02*(1-S(t/.4)))),hands=STIFF,look=to((-.9,-7,2.7)),lean=lambda t:(0,0),face={'lid':[[0,.05]],'smile':[[0,.3]]},blinks=[1.1,3.2]),b=Bb(.3,look=lambda t:(V((-.3,.3,2.0)),.85)),u=Us((-2.75,-.62),68,yaw=[[0,10],[1.6,24]],neck=16,mouth='bill',mid=.20,mx=90,off=(0,-.01,-.075)),cam=Cam((-.35,-4.55,1.70),(-.72,.2,1.66),27,(-.6,0,1.6),9.)),
 dict(id='S32',set='front',st=dict(scr='cheap',night=True),s=2.9,board=[1.3],name="That's a hundred",size='Close-up',vo=[('b10',1.35)],what='The Unicorn pushes the hundred across with its nose. "That\'s a hundred."',do=['bill',openr(lambda t:Tr((.62,.30,.945))@Ro(25,'Z'))],u=Us(lambda t:(.12,-.98+.17*S((t-.2)/.7)),180,neck=[[0,-62],[1.3,-62],[1.9,-46]],head=[[0,26],[1.3,26],[1.9,16]]),cam=Cam((-.62,1.12,1.46),(.10,-.06,1.10),30,'u',9.)),
 dict(id='S33',set='front',st=dict(scr='cheap',night=True),s=3.9,board=[.9,2.9],name='For beans!',size='Low angle',vo=[('z16',.55),('z17',2.2)],what='Nobody has ever paid that much for him. "A hundred." He puts a hand on his heart. "For beans!"',z=Z((-.25,.33),12,.6,z=.90,hands=HEART(1.6),look=lambda t:(V((.2,-.5,1.1)).lerp(V((.6,-3,2.5)),S((t-1.7)/.4)),.85),lean=lambda t:(12-15*S((t-1.6)/.5),0),face={'lid':[[0,.05]],'shock':[[0,.7],[1.4,.4],[1.8,0]],'smile':[[1.5,0],[2.0,1.15]],'flat':[[1.5,0],[1.9,.5]],'perk':[[0,1]]},blinks=[1.6]),cam=Cam((.22,-1.02,1.62),(-.24,.25,2.52),28,'z',7.)),
 dict(id='S34',set='yard',s=2.3,board=[1.1],name='Beans to go',size='Wide',gallop=1,what='The Unicorn takes its shopping home at a gallop. The shopping has its arms up.',do=[_bag],u=Ug(-15.,warm=.8),z=Z((0,0),90,.2,fling=_fl,cane=0,hands=hands(R=H(lambda t:(.42,.06,.52+.05*sin(t*13)),(.2,.1,1),(0,1,0),8),L=H(lambda t:(.42,.06,.52+.05*sin(t*13+1)),(.2,.1,1),(0,1,0),8)),look=lambda t:(V((GX(t,-15.)+9,-8.5,3.2)),.8),face=JOY),cam=Cam(lambda t:(GX(t,-15.)*.93+.2,-13.9,1.12),lambda t:(GX(t,-15.)-.1,RY,1.72),31,'z',9.)),
 dict(id='S35',set='yard',s=3.4,board=[1.6],name='Good beans',size='Medium close',vo=[('z18',.4)],gallop=1,what='"Good beans! These are good beans!"',do=[_bag2],u=Ug(-13.,warm=.8),z=Z((0,0),90,.4,fling=_fl2,cane=0,hands=hands(R=H(lambda t:(.42,.10,.40+.05*sin(t*13)),(.2,.2,1),(0,1,0),8),L=H(lambda t:(.42,.10,.40+.05*sin(t*13+1)),(.2,.2,1),(0,1,0),8)),look=lambda t:(V((GX(t,-13.)+4,-11,3.1)),.85),face=JOY),cam=Cam(lambda t:(GX(t,-13.)+2.9,RY-2.9,1.95),lambda t:(GX(t,-13.)+.25,RY,2.50),42,'z',9.)),
 # ---- home
 dict(id='S36',set='yard',s=6.0,board=[1.4,4.4],name='Come in my house',size='Medium wide',vo=[('z19',.4),('z20',4.05)],what='He always says it. "Nobody comes in my house." The Unicorn paid a hundred. "Come in my house."',door=lambda t:.55*S((t-3.55)/.5),z=Z((-.42,1.55),28,.3,look=lambda t:(V((.5,.3,1.85)).lerp(V((-1.2,-2.5,1.9)),S((t-2.5)/.3)-S((t-3.4)/.3)),.85),hands=hands(R=CANE,L=H([[3.5,[.30,.05,-.31]],[4.0,[.46,.18,-.14]]],[[3.5,[-.65,.55,-.45]],[4.0,[.7,.5,.2]]],[[3.5,[-.4,-.2,-.6]],[4.0,[0,.3,1]]],[[3.5,38],[4.0,12]])),face={'lid':[[0,.35],[2.6,.1],[3.6,.45]],'frown':[[0,.4],[2.6,0]],'smile':[[3.4,0],[4.0,1.]],'perk':[[2.4,0],[2.6,1]]},blinks=[2.55,5.4]),u=Us((.62,-.72),188,yaw=[[0,14],[2.7,14],[3.1,24]],neck=15),cam=Cam((-1.75,-1.62,1.52),(.10,1.35,1.74),25,'z',9.)),
 dict(id='S37',set='pad',s=3.3,board=[1.6],name='Nobody gets in now',size='Close-up',vo=[('z21',1.05)],lockclick=.75,exposure=.45,what='The new padlock, on the inside of his front door. CLICK. "Nobody gets in now."',do=['doorlock'],fill=9,z=Z((-2.84,-.62),-128,.3,look=lambda t:(V((-3.5,.05,1.45)),.9),lean=lambda t:(10,0),hands=hands(R=CANE,L=H([[0,[-3.40,-.10,1.80]],[.55,[-3.42,-.08,1.74]],[.75,[-3.44,-.08,1.675]],[1.3,[-3.30,-.26,1.62]]],(-.35,.85,-.25),(-.3,-.3,-.9),24,world=1)),face={'smile':[[0,.3],[.9,.9]],'lid':[[0,.45]]},blinks=[2.3]),cam=Cam((-2.62,1.12,1.50),(-3.22,-.16,1.58),28,'z',9.)),
 dict(id='S38',set='pad',s=2.6,board=[1.5],name='It brought its own',size='Over the shoulder',what='He turns round. The Unicorn is in his front room, with the can opener in its teeth.',ting=1.0,exposure=-.45,fill=3,do=['gleam'],z=Z((-2.70,-.35),92,.5,look=to((-.6,.0,1.85)),hands=STAND2),u=Us((.72,.05),-90,neck=16,yaw=0,mouth='opener',mid=.0,mz=0,off=(0,-.03,0)),cam=Cam((-3.35,-.92,1.98),(-.5,.0,1.72),27,'u',9.)),
 dict(id='S39',set='pad',s=2.9,board=[1.5],name="I'm not beans",size='Close-up',vo=[('z22',.75)],what='His shades go down. "I\'m not beans." The can opener starts.',whirr=[(2.05,2.9)],exposure=.0,fill=6,do=['doorlock'],z=Z((-2.70,-.46),84,.1,look=to((-.6,.0,1.85)),lean=lambda t:(2-6*S((t-.2)/.3),0),hands=STAND2,face={'slip':[[.2,0],[.55,.55]],'lid':[[0,.3],[.4,0]],'shock':[[1.9,0],[2.1,1]],'perk':[[.2,0],[.4,1]],'frown':[[.4,.4]]},blinks=[.3]),cam=Cam((-1.42,-.38,1.80),(-2.78,-.22,1.80),36,'z',6.)),
 dict(id='S40',set='yard',s=4.2,board=[2.0],name="I'm not beans! I'm not beans!",size='Wide',vo=[('z23',.75)],rattle=[(.5,1.5),(1.9,3.1)],what='Outside, the street is quiet. His front door shakes. It is locked very well. "I\'m not beans! I\'m not beans!"',door=lambda t:.035*max(0,sin(t*34))*(1 if .5<t<1.5 or 1.9<t<3.1 else 0),cam=Cam((.75,-6.3,1.35),(.0,2.9,2.15),30,(0,2.9,1.6),9.)),
 dict(id='S41',set='aisle',st=dict(tag='title'),s=4.6,board=[2.2],name='The end',size='Title card',what='NOT BEANS, and the credits.',cam=Cam((0,-1.25,.42),(0,0,.17),42,(0,0,.12),11.)),
]
# ---------------------------------------------------------------- little jobs that need the scene
def _mic(R):
    import base, market as M
    from base import mat, tube, empty, lathe
    k=mat('MicK',(.02,.02,.022),.4); tube([(.30,.58,.905),(.30,.60,1.05),(.32,.66,1.20),(.36,.78,1.33)],[.010,.007,.007,.007],k,10); o=lathe([(0,0),(.020,0),(.024,.02),(.024,.06),(0,.075)],mat('MicF',(.05,.05,.055),.9),20,'micf'); o.location=(.36,.78,1.32); o.rotation_euler=(-.75,0,-.2); lathe([(0,0),(.07,0),(.065,.02),(0,.025)],k,24,'micb').location=(.30,.58,.902)
def _caneout(R):
    import zebra as Zb; c=Zb.cane(); c.rotation_mode='XYZ'
    for f in R.fr: t=R.T(f); c.location=(.40+.01*sin(t*9),-.20,1.13); c.rotation_euler=(-.10,-.06,.4); c.keyframe_insert('location',frame=f)
def _sticker(R):
    c=R.S['cut']
    for f in R.fr: R.hide(c,R.T(f)>=1.15,f)
def _bill(R):
    import setpieces as SP; b=SP.bill(.40,.17)
    for f in R.fr: t=R.T(f); R.key(b,Tr((-.08,.05+.17*S((t-.2)/.7)+.02,.918))@Tr((.40,0,0))@Ro(184,'Z'),f)
def _nolock(R): screen((0,'lock'),(1.9,'cheap'))(R)
def _doorlock(R):
    """the padlock in its hasp, on the inside of his front door"""
    import market as M, base; from base import mat, box
    X=-3.6; st=mat('Hasp',(.75,.75,.77),.25,1.); y=.02; box((X-.02,y-.20,1.545),(X+.02,y+.20,1.615),st,'hasp',.004); e,s=M.padlock(2.4); e.location=(X+.055,y,1.35); e.rotation_euler=(0,0,pi/2)
    for f in R.fr: t=R.T(f); s.location.z=.075+.020*(1-S((t-.66)/.08) if R.shot['id']=='S37' else 0); s.keyframe_insert('location',frame=f)
def _gleam(R):
    import bpy, base
    l=bpy.data.lights.new('gl','AREA'); l.size=.25; l.color=(1,.97,.9); o=base.link(bpy.data.objects.new('gl',l)); o.location=(-1.3,-1.1,2.3); o.rotation_euler=(V((-.22,.05,1.78))-o.location).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
    for f in R.fr: t=R.T(f); l.energy=8+34*math.exp(-((t-1.1)/.16)**2); l.keyframe_insert('energy',frame=f)
JOBS=dict(mic=_mic,caneout=_caneout,sticker=_sticker,bill=_bill,nolockscreen=_nolock,doorlock=_doorlock,gleam=_gleam)
for s in SHOTS:
    if 'do' in s: s['do']=[JOBS[x] if isinstance(x,str) else x for x in s['do']]
START={}; TOTAL=0.
for s in SHOTS: START[s['id']]=TOTAL; TOTAL+=round(s['s']*FPS)/FPS
if __name__=='__main__': t=0; [print(s['id'],round(t,2),s['s'],s['name']) or (t:=t+s['s']) for s in SHOTS]; print('total',round(t,1),len(SHOTS))
