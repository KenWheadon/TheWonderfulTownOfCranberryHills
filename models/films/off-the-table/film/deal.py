"""OFF THE TABLE: everything that ends up on the table, and then off it.  The table's sign, the gold pen, the case of money, the zebra's ticket, the clipboard,
and the loose parts of Gold Suit Man: Limb (an arm or a leg that can move by itself), Whole (his body or his head, put anywhere)."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import base, man as MN, actor as X, goods as GD, setpieces as SP, food as FD, office as O
from base import box, mat, lathe
from people import prim, link
from motion import frame
V=Vector; pi=math.pi; TZ=.76; TX0,TX1,TY=-2.6,-.5,.46
LIMBS=('armL','armR','legL','legR')
gold=lambda:mat('DealGold',(1.,.62,.16),.20,1.)
def root(n): return O.root(n)
def into(e,L): return O.into(e,L)
def table(M):
    box((TX0,-TY,TZ-.06),(TX1,TY,TZ),M['top'],'table',.012)
    for x in(TX0+.35,TX1-.35): box((x-.06,-.30,0),(x+.06,.30,TZ-.06),M['wood'],'tl',.01)
    box((TX0+.4,-.03,.10),(TX1-.4,.03,.62),M['wood'],'panel')
def sign():
    """a little card in a brass foot: THIS TABLE FOR SALE; the same on both sides"""
    c=mat('SignCard',(.88,.86,.78),.7); k=mat('SignInk',(.02,.02,.025),.6); r=mat('SignRed',(.70,.02,.02),.5); L=[box((-.150,-.006,.014),(.150,.006,.196),c,'sg',.003),box((-.160,-.028,0),(.160,.028,.020),gold(),'sf',.005)]
    for y,rz in((-.0075,0),(.0075,180)): L+=[SP.text('THIS TABLE',(0,y,.150),.041,k,(90,0,rz),.0004),SP.text('FOR SALE',(0,y,.084),.058,r,(90,0,rz),.0004)]
    return into(root('sign'),L)
def pen():
    """a fat gold fountain pen lying along X"""
    g=gold(); b=mat('PenBlack',(.01,.01,.012),.12,Coat_Weight=1.); P=[(0,-.080),(.006,-.079),(.0085,-.070),(.0095,-.02),(.0098,.0)]; Q_=[(.0108,.0),(.0110,.02),(.0106,.070),(.007,.080),(0,.081)]
    L=[lathe(P,g,28,'pa',None,False),lathe(Q_,g,28,'pb',None,False),lathe([(.0114,-.002),(.0120,.001),(.0120,.006),(.0112,.009)],b,28,'pr',None,False)]
    for o in L: o.data.transform(Matrix.Rotation(pi/2,4,'Y'))
    L.append(box((.012,-.0025,.010),(.070,.0025,.0145),g,'clip',.001)); e=into(root('inner'),L); e.scale=(1.7,)*3; return into(root('pen'),[e])
def wad(k=0):
    g=mat('WadGreen',(.23,.38,.20),.8); w=mat('WadBand',(.85,.80,.60),.7); e=box((-.052,-.026,0),(.052,.026,.021),g,'wad',.0015); b=box((-.012,-.0268,-.0004),(.012,.0268,.0216),w,'band'); b.parent=e; return e
def case():
    """a gold briefcase full of money, open; the hinge is at +X, so it faces -X"""
    c=GD.Case(loaf=False); e=root('case')
    for n,col in(('CaseAl',(1.,.62,.16)),('CaseEdge',(.75,.40,.06))):
        m=bpy.data.materials.get(n)
        if m: m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*col,1); m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1.
    c.root.parent=e; c.root.rotation_euler=(0,0,-pi/2); c.lid.rotation_euler=(math.radians(-100),0,0); e.scale=(1.15,)*3
    for i in range(4):
        for j in range(4): w=wad(); w.parent=c.root; w.location=(-.166+.111*i,-.098+.063*j,.036); w.rotation_euler=(0,0,0)
    for i,(x,y) in enumerate(((-.10,-.05),(.03,-.06),(.12,.04),(-.05,.05),(.02,.02))): w=wad(); w.parent=c.root; w.location=(x,y,.058); w.rotation_euler=(0,0,.3*i-.6)
    return e
def ticket(n='2'):
    p=mat('Ticket',(.90,.42,.40),.8); return into(root('ticket'),[box((-.045,-.001,-.035),(.045,.001,.035),p,'tk'),SP.text(n,(0,-.0016,-.002),.058,mat('SignInk',(.02,.02,.025),.6),(90,0,0),.0002)])
def clipboard():
    """held flat: the paper looks up +Z, the top edge is at +Y"""
    L=[box((-.115,-.16,-.004),(.115,.16,.004),mat('ClipWood',(.20,.09,.035),.5),'cb',.003),box((-.10,-.15,.004),(.10,.125,.007),mat('Paper2',(.86,.85,.80),.8),'pp'),box((-.05,.12,.004),(.05,.155,.016),mat('ClipSteel',(.6,.6,.62),.25,1.),'cl',.003)]; L+=[box((-.08,.09-.03*i,.0072),(.08-.03*(i%3),.093-.03*i,.0076),mat('SignInk',(.02,.02,.025),.6),'ln') for i in range(7)]
    return into(root('clip'),L)
def biro():
    b=mat('BiroRed',(.60,.02,.03),.3,Coat_Weight=.6); return into(root('biro'),[lathe([(0,-.07),(.0015,-.069),(.0045,-.055),(.0045,.07),(0,.071)],b,14,'bi',None,False)])
PROPS=dict(sign=sign,pen=pen,case=case,ticket=ticket,clipboard=clipboard,biro=biro,wad=lambda:into(root('wadr'),[wad()]))
# ------------------------------------------------------------------ the parts of the man
def keep(k):
    """only one part of him: 'armL', 'armR', 'legL', 'legR', 'body' (no arms, legs or head) or 'head'"""
    h=MN.man(); cuts=[k] if k in LIMBS else ['head'] if k=='head' else [*LIMBS,'head']; MN.split(h,cuts)
    for r in list(h.region):
        if r!=k and h.region[r]: MN.drop(h,r)
    return h
class Loose(X.Actor):
    def __init__(s,h,**k): super().__init__(h,'77_02',time=0.,t0=1.,pin=True,floor=False,**k); s.turn=0; v=s.c.sample(s.ct(0))[1][0]@np.array([0,-1,0]); s.turn=-(math.atan2(v[1],v[0])+pi/2); s._memo={}
class Limb(Loose):
    """an arm or a leg.  fn(t) -> dict(w=wrist or ankle, d1=, d2= directions of the upper and lower half, hd= direction of the hand or foot, pn= which way the palm (or the toes' top) looks,
    curl=[(a,b,c) for index, middle, ring, pinky], thumb=degrees)"""
    def __init__(s,k,fn): h=keep(k); s.kk=k; s.fn=fn; s.S='Left' if k[-1]=='L' else 'Right'; s._m={}; super().__init__(h); s.J=h.joint[k]
    def solve(s,t):
        q=round(t*2400)
        if q in s._m: return s._m[q]
        s.tw=t; G,P=super().solve(t); G={k:v.copy() for k,v in G.items()}; P={k:v.copy() for k,v in P.items()}; d=s.fn(t); S=s.S; arm=s.kk[:3]=='arm'; A,F,H=(S+'Arm',S+'ForeArm',S+'Hand') if arm else (S+'UpLeg',S+'Leg',S+'Foot')
        tip=s.head[H+'Middle1'] if arm else s.head[S+'ToeBase']; n=s.palm(S) if arm else V((0,-1,0)); ds=[V(d['d1']).normalized(),V(d.get('d2',d['d1'])).normalized(),V(d.get('hd',d['d1'])).normalized()]; pn=V(d['pn']); pa=V(d.get('pa',d['pn'])); rest=[s.head[F]-s.head[A],s.head[H]-s.head[F],tip-s.head[H]]
        nn=[n,n,n] if arm else [n,n,V((0,0,1))]
        for i,b in enumerate((A,F,H)):
            old=G[b].copy(); G[b]=frame(ds[i],pn if i==2 else pa)@frame(rest[i],nn[i]).inverted()
            for c in s._kids(b)[1:]: G[c]=G[b]@old.inverted()@G[c]
        if arm:
            cu=d.get('curl',[(12,12,8)]*4)
            for b in s._kids(H)[1:]:
                p=s.parent[b]; j=int(b[-1]) if b[-1].isdigit() else 0
                if 'Thumb' in b: G[b]=G[p]@s.thumb(b,S,d.get('thumb',10))
                elif j in(1,2,3):
                    i=[x for x,nm in enumerate(('Index','Middle','Ring','Pinky')) if nm in b]; G[b]=G[p]@X.rot(s.fax(b,S),cu[i[0]][j-1] if i else 0)
                else: G[b]=G[p]
        else: G[S+'ToeBase']=G[H]
        for b in s._kids(A)[1:]: p=s.parent[b]; P[b]=P[p]+G[p]@(s.head[b]-s.head[p])
        s._m[q]=(G,P); return G,P
    def world(s,t=None):
        t=s.tw if t is None else t; G,P=s.solve(t); H=s.S+('Hand' if s.kk[:3]=='arm' else 'Foot'); return Matrix.Translation(V(s.fn(t)['w'])-P[H])
class Whole(Loose):
    """a bust, a torso or a head, put anywhere.  M(t): the world matrix of its foot point (where the legs were) or, for the head, of the middle of the head"""
    def __init__(s,h,M,head=False): super().__init__(h); s.M=M; s.hd=head; s.HC=V((0,0,h.sk_mouth.z+.045)); s.LJ=(h.joint['legL']+h.joint['legR'])/2 if not head and 'legL' in getattr(h,'joint',{}) else V((0,0,.70))
    def world(s,t=None):
        t=s.tw if t is None else t; G,P=s.solve(t)
        if s.hd: x=P['Head']+G['Head']@(s.HC-s.head['Head']); return s.M(t)@G['Head'].inverted().to_4x4()@Matrix.Translation(-x)
        x=P['Hips']+G['Hips']@(V((0,s.head['Hips'].y,s.LJ.z))-s.head['Hips']); return s.M(t)@Matrix.Translation(-x)
