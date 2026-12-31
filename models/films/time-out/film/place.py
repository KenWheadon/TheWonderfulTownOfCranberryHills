"""place.py : Doreen's Diner on a day with one slice of pie, the line for it, and the shadow dimension.
x runs along the counter (y=0), the kitchen is at -y, the windows at +y. The line goes from the counter to the window. PIE: where the slice stands."""
import bpy, math, os, random, numpy as np
from mathutils import Vector, Matrix, Quaternion
import diner as D; D.H=3.4
import base, room as RM, noon as NN, setpieces as SP, gear as G, place_k as PK, void as VD, noise as NO, cyclops as CY, acting as AC
from base import mat, box, boxes, lathe, mesh, tube, empty, link
from people import prim
from motion import smooth
from acting import ev
PK.BOOTHS=(-3.75,); V=Vector; pi=math.pi; FILL=30; AO=.62; EXPOSURE=.10
PIE=V((-.42,.12,1.05)); CLOCK=V((0,D.YK+.07,2.56)); LINE=[(.10,1.02),(.62,1.80),(1.14,2.52),(1.72,3.20),(2.34,3.86)]
MAKE=dict(d=PK.doreen,n=NN.man,q=NO.mime,c=NO.chips,h=NO.loudshirt,y=CY.cyclops); KIND=dict(d='doreen',n='noon',y='cyclops')
EYES=('eyes','neye','niris','cyceye')
def clock(at,rot,R,sec,mins=130.,r=.33):
    """sec: second hand, 0..60, a function of the time"""
    e=empty('clk',at,rot); w=mat('ClkW',(.90,.88,.80),.35,emit=.12); c=mat('ClkC',(.78,.79,.81),.12,1.); k=mat('ClkK',(.015,.015,.018),.4); rd=mat('ClkR',(.80,.02,.02),.4); T=Matrix.Rotation(pi/2,4,'X')
    for pr,m in(([(0,.0),(r*.96,.0),(r*.96,.006),(0,.006)],w),([(r*.94,-.02),(r*1.06,-.02),(r*1.08,.02),(r*1.02,.045),(r*.955,.03),(r*.94,.006)],c)): o=lathe(pr,m,64,'clk',None,False); o.matrix_basis=T; o.parent=e
    for i in range(60): a=2*pi*i/60; b=i%5==0; o=prim('box',V((r*.86*math.sin(a),-.008,r*.86*math.cos(a))),((.014 if b else .004),.002,(.055 if b else .022)),k,(0,a,0),0); o.parent=e
    for i in range(1,13): a=2*pi*i/12; o=SP.text(str(i),(r*.66*math.sin(a),-.009,r*.66*math.cos(a)),.068,k); o.parent=e
    def hand(l,w_,m,y,back=.0): h=empty('h'); h.parent=e; h.location=(0,y,0); q=prim('box',V((0,0,(l-back)/2)),(w_,.003,l+back),m,bevel=0); q.parent=h; return h
    hh,mh,sh=hand(r*.42,.020,k,-.012),hand(r*.68,.013,k,-.016),hand(r*.80,.007,rd,-.020,r*.18); o=prim('cyl',V((0,-.020,0)),(.028,.028,.010),rd,(pi/2,0,0),0); o.parent=e; hh.rotation_euler=(0,math.radians(mins/2),0); mh.rotation_euler=(0,math.radians(mins%60*6),0)
    for f in R.fr: sh.rotation_euler=(0,math.radians(6*ev(sec,R.T(f))),0); sh.keyframe_insert('rotation_euler',frame=f)
    return e
def ticks(*T,s0=57.):
    """a second hand that jumps at each of these moments, and shivers"""
    def f(t):
        n=sum(1 for q in T if t>=q); l=max([q for q in T if t>=q],default=-9); return s0+n+.35*math.exp(-(t-l)*16)*math.cos((t-l)*60)
    return f
def pie(R,gone=None,at=None,card=True,stand=True):
    """on a cake stand, with a card. gone: 0..1 at board time, or the second at which it is simply not there any more"""
    e=empty('pie',ev(at,0.) if at else PIE); w=mat('StandW',(.86,.85,.82),.12,Coat_Weight=1.)
    if stand: lathe([(0,0),(.095,0),(.098,.006),(.030,.026),(.020,.110),(.022,.200),(.032,.245),(.165,.258),(.170,.268),(.160,.270),(0,.266)],w,48,'st',e,False)
    p=empty('slice'); p.parent=e; p.location=(0,0,.270 if stand else .01); p.rotation_euler=(0,0,math.radians(-62)); p.scale=(1.55,)*3; NN.pie(p,0.); cr=mat('Cream3',(.92,.90,.84),.5)
    for i,(r,z) in enumerate(((.036,.062),(.027,.078),(.016,.092))): o=prim('sph',V((.005,0,z)),(r*2,r*2,r*1.2),cr,seg=18); o.parent=p
    o=prim('sph',V((.005,0,.106)),(.022,.022,.022),mat('Cherry',(.55,.010,.014),.15,Coat_Weight=1.),seg=16); o.parent=p
    if gone is not None:
        for f in R.fr: R.hide(p,R.T(f)<gone,f)
    if callable(at):      # somebody is pulling it
        for f in R.fr: e.location=V(at(R.T(f))); e.keyframe_insert('location',frame=f)
    if card: c=empty('cards',PIE); tent(c,(.0,.245,.0),180); tent(c,(.05,-.235,0),0,.7)
    R.pie=p; return e
def tent(e,at,rot,s=1.):
    c=empty('tent',at,rot); c.parent=e; c.scale=(s,)*3; w=mat('CardW',(.92,.90,.82),.6); r=mat('CardR',(.62,.015,.02),.5); o=mesh('tc',[(-.105,-.05,0),(.105,-.05,0),(.105,0,.125),(-.105,0,.125),(-.105,.05,0),(.105,.05,0)],[(0,1,2,3),(3,2,5,4)],w,False,c); o.modifiers.new('s','SOLIDIFY').thickness=.002; a=math.degrees(math.atan2(.125,.05))
    for s_,z,sz in(('LAST',.70,.058),('SLICE',.30,.052)): q=SP.text(s_,(0,-.05*(1-z)-.003,.125*z),sz,r,(a,0,0)); q.parent=c
def turn_sign(at=(.62,1.55,2.62),yaw=24):
    """hangs over the line, so that it is in nobody's way"""
    c=mat('PoleC',(.78,.79,.81),.15,1.); w=mat('TurnW',(.90,.88,.80),.5,emit=.10); r=mat('TurnR',(.60,.015,.02),.5); e=empty('ts',at,yaw); box((-.60,-.015,-.19),(.60,.015,.19),w,'tb',.004,e); box((-.62,-.010,-.21),(.62,.010,.21),r,'tr',.004,e)
    for x in(-.5,.5): tube([(x,0,.2),(x,0,D.H-at[2])],.006,c,6,'tc',e)
    for rot in(0,180):
        for s,z,sz in(('PLEASE WAIT',.085,.135),('YOUR TURN',-.080,.135)): o=SP.text(s,(0,-.0165 if rot==0 else .0165,z),sz,r,(90,0,rot)); o.parent=e
def goat(R,x=-1.75,yaw=78,**k):
    """he starts at the far end of the counter, and every time we look he is a little closer"""
    return AC.goat(R,**{**dict(at=lambda t:(ev(x,t),.02),z=1.05,yaw=yaw),**k})
def goatline(R,at,yaw=-14,**k):
    """he stands in the line like everybody else. He is not tall, so it is easy to miss him"""
    return AC.goat(R,**{**dict(at=at,z=0.,yaw=yaw),**k})
def coffee(R,at=(.62,-.12,1.05)):
    lathe([(0,0),(.034,0),(.040,.006),(.041,.09),(.037,.09),(.036,.012),(0,.010)],mat('MugW',(.86,.85,.82),.15,Coat_Weight=1.),28,'mg',empty('m',at),False); o=lathe([(0,.074),(.036,.074)],mat('Coff',(.05,.018,.008),.05,Coat_Weight=1.),28,'cf',empty('m',at),False); return o
def pot():
    e=empty('pot'); e.rotation_mode='QUATERNION'; gl=mat('CoffeeG',(.05,.018,.008),.03,Coat_Weight=1.); lathe([(0,0),(.070,0),(.082,.03),(.080,.07),(.050,.125),(.056,.145),(0,.14)],gl,28,'pot',e); c=mat('PotH',(.75,.18,.02),.4); lathe([(.052,.120),(.056,.122),(.056,.136),(.052,.138)],c,28,'pr',e,False); tube([(.050,0,.130),(.115,0,.128),(.122,0,.09),(.118,0,.03)],.011,c,10,'ph',e); return e
def stream(R,p0,p1,on):
    """coffee between two places while on(t)"""
    o=tube([V(p0),V(p0)+V((-.02,0,-.03)),V(p1)+V((0,0,.03)),V(p1)],[.007,.006,.005,.006],mat('Coff2',(.06,.022,.010),.05,Coat_Weight=1.),10,'str')
    for f in R.fr: R.hide(o,on(R.T(f)),f)
def tiles():
    pass
def lights(view):
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(1.,.93,.84,1); b.inputs[1].default_value=.42; A=G.area
    if view!='W': A((-1.4,2.8,3.2),(0,0,1.1),1.8,120,(1.,.95,.88)); A((2.2,1.4,3.1),(.2,-.6,1.1),1.4,55,(1.,.88,.70)); A((0,-1.0,3.2),(0,-2.1,1.6),2.0,60,(1.,.84,.64))
    if view!='K': A((1.2,1.2,3.3),(1.0,2.2,1.),2.2,130,(1.,.95,.88)); A((-1.8,-1.2,3.1),(.4,1.4,1.3),1.6,75,(1.,.88,.72)); A((2.6,-1.0,2.9),(.8,1.8,1.3),1.4,45,(.85,.93,1.)); A((1.0,2.6,3.2),(1.,4.4,1.2),2.4,70,(1.,.93,.82))
def build(R,view='W',sec=57.,pie_=True,gone=None,stools=True,sign=True,mug=False,pie_at=None,**k):
    """view: K towards the kitchen, W towards the window, A both, S the shadow dimension"""
    if view=='S': return shadow(R,sec=sec,**k)
    M=D.pal(); D.put=RM.cake; D.menu=lambda *a:None; D.floor(); D.counter(M); wl=D.kitchen(M) if view!='W' else []; fr=PK.front(M) if view!='K' else []
    if view!='K':      # what is across the street
        r=random.Random(5); g=mat('HsW',(.16,.22,.28),.3,emit=.25); fw=mat('HsF',(.92,.90,.84),.6,emit=.35); it=[]
        for i in range(26):
            x=-12+i*.98
            for z in(1.55,2.75): it+=[((x-.27,8.53,z-.40),(x+.27,8.56,z+.40),1),((x-.22,8.50,z-.35),(x-.015,8.54,z+.35),0),((x+.015,8.50,z-.35),(x+.22,8.54,z+.35),0)]
        o=boxes(it,[g,fw],'hsw'); fr=fr+[o]; n=mat('NeonR2',(1.,.10,.16),.4,emit=7); b=mat('NeonB2',(.10,.85,.85),.4,emit=5); [SP.text(s,(x_,D.YW-.03,z),q,m,(90,0,0),.006) for s,x_,z,q,m in(('PIE',-.2,2.10,.40,n),('AND SOUP',-.2,1.78,.13,b))]
    if stools:
        for x in(-3.6,-2.7,-1.8,3.9): prim('cyl',V((x,.86,.36)),(.06,.06,.72),M['chrome'],bevel=0); prim('cyl',V((x,.86,.02)),(.36,.36,.04),M['chrome'],bevel=.01,seg=32); prim('cyl',V((x,.86,.70)),(.38,.38,.07),M['chrome'],bevel=.01,seg=36); prim('cyl',V((x,.86,.755)),(.37,.37,.07),M['red'],bevel=.03,seg=36)
    e=[box((D.X0-.1,D.YK,0),(D.X0,D.YW,D.H),M['cream'],'ws'),box((D.X1,D.YK,0),(D.X1+.1,D.YW,D.H),M['cream'],'ws'),box((D.X0-.2,D.YK-2.,D.H),(D.X1+.2,D.YW+.12,D.H+.05),mat('CeilD',(.60,.55,.46),.9),'ceil')]
    for o in wl+e+fr: o.visible_diffuse=False; o.visible_shadow=False
    if view!='W': clock(CLOCK,180,R,sec)
    if sign: turn_sign()
    if pie_: pie(R,gone,pie_at)
    if mug: coffee(R)
    D.condiments(M,(1.75,-.06)); lights(view)
# ---------------------------------------------------------------- the shadow dimension
def shadow(R,sec=58.,tally=0,floor_tally=0,seat=True,hat=False,web=False,lamp=1.,wall=True,see=(-1,1)):
    """a chair, a corner, and nothing else in any direction"""
    sc=bpy.context.scene; w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.07,.22,1); w.node_tree.nodes['Background'].inputs[1].default_value=.16; sk=VD.dark('Sky',0.,stars=.75); o=prim('sph',V((0,0,0)),(60,60,60),sk,seg=32); o.visible_diffuse=False; o.visible_shadow=False; o.visible_glossy=False
    m=mat('Nothing',(.030,.024,.060),.35); t=m.node_tree; N,L=t.nodes,t.links; g=N.new('ShaderNodeNewGeometry'); ln=N.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; L.new(g.outputs['Position'],ln.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=1.2; mr.inputs[2].default_value=4.6; L.new(ln.outputs['Value'],mr.inputs[0]); mx=N.new('ShaderNodeMixShader'); L.new(mr.outputs[0],mx.inputs[0]); L.new(N['Principled BSDF'].outputs[0],mx.inputs[1]); tr=N.new('ShaderNodeBsdfTransparent'); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],[n for n in N if n.type=='OUTPUT_MATERIAL'][0].inputs[0]); q=mesh('nf',[(-6,-6,0),(6,-6,0),(6,6,0),(-6,6,0)],[(0,1,2,3)],m,False)
    if wall:
        cr=mat('ShW',(.62,.56,.44),.8); te=mat('ShT',(.10,.30,.29),.6); wd=mat('ShB',(.30,.16,.07),.5); r=random.Random(5)
        for sd in(-1,1):
            n0=set(bpy.data.objects); e=empty('wl',(0,1.15,0)); e.rotation_euler=(0,0,sd*-math.radians(45)); f=lambda a,b:(min(a,b),max(a,b)); x=lambda a,b:f(sd*a,sd*b)
            for (a,b),(z0,z1),y,mm in((x(0,1.45),(.0,.62),.0,te),(x(0,1.45),(.62,1.75),.0,cr),(x(0,1.45),(.60,.66),-.02,wd),(x(0,1.45),(0,.10),-.02,wd)): box((a,y,z0),(b,.06,z1),mm,'sw',.002,e)
            k=mat('Tally',(.05,.035,.03),.9); it=[]; n=tally//2; i=0; cols=26
            while i<n:
                gx,gz=(i//5)%cols,(i//5)//cols; j=i%5; X=.06+gx*.052+r.uniform(-.004,.004); Z=1.66-gz*.075+r.uniform(-.004,.004)
                if Z<.70: break
                if j<4: it.append(((sd*(X+j*.009)-.0016,-.004,Z-.026),(sd*(X+j*.009)+.0016,.001,Z+.026)))
                else: it.append(((sd*(X-.006) if sd>0 else sd*(X+.034),-.0045,Z-.004),(sd*(X+.034) if sd>0 else sd*(X-.006),.001,Z+.001)))
                i+=1
            if it: boxes(it,k,'tl',0,e)
            if sd not in see: [setattr(o,'hide_render',True) for o in set(bpy.data.objects)-n0]
    if floor_tally:
        r=random.Random(8); it=[]; k2=mat('Tally2',(.62,.58,.70),.9)
        for i in range(floor_tally):
            a=r.uniform(0,2*pi); q=1.0+3.4*math.sqrt(r.random()); X,Y=q*math.cos(a),q*math.sin(a)
            for j in range(4): it.append(((X+j*.03-.004,Y-.06,.001),(X+j*.03+.004,Y+.06,.004)))
        boxes(it,k2,'tf')
    clock((.0,1.02,2.12),0,R,sec,r=.24)
    if seat: chair(hat=hat)
    A=G.area; A((0,-.7,4.6),(0,.4,.6),.5,150*lamp,(1.,.94,.84)); A((-2.6,-2.4,2.2),(0,.3,.9),1.2,34*lamp,(.60,.50,1.))
def chair(at=(0,.30,0),rot=0,hat=False):
    """a small wooden chair. It is quite an ordinary one"""
    e=empty('chair',at,rot); w=mat('ChairW',(.42,.21,.08),.45,Coat_Weight=.3)
    for sx in(-1,1):
        tube([(sx*.17,-.17,0),(sx*.165,-.165,.44)],.016,w,10,'cl',e); tube([(sx*.17,.18,0),(sx*.165,.165,.44),(sx*.165,.20,.90)],.017,w,10,'cl',e)
    box((-.20,-.20,.43),(.20,.19,.462),w,'cs',.01,e)
    for z in(.60,.72,.84): box((-.16,.172,z-.028),(.16,.192,z+.028),w,'cr',.006,e)
    for sx in(-1,1): tube([(sx*.17,-.17,.20),(sx*.168,.17,.20)],.009,w,8,'cb',e)
    return e
def beard(R,who,L=.8,floor=None):
    """from under the moustache to wherever it has got to in the meantime"""
    from film import headm; a=R.A[who]; r=random.Random(3); m=mat('BeardG',(.50,.49,.47),.8); c=a.p.sk_mouth+V((0,-.055,-.03)) if hasattr(a.p,'sk_mouth') else V((0,-.1,1.6)); no=R.NO[who]; c=no.c+V((0,-.034,-.105)); T0=R.T(R.fr[len(R.fr)//2]); M=headm(a,T0); H=[]
    for i in range(420):
        x=r.uniform(-1,1); y=r.uniform(-1,1)*(1-x*x)**.5; p=M@(c+V((x*.075,-.004+.020*y,.012*(1-x*x)))); q=[]; l=L*(1-.35*x*x)*r.uniform(.75,1.05); d=M.to_3x3()@V((0,-1,0)); d.z=0; d.normalize(); sd=V((-d.y,d.x,0)); z=p.z
        for j in range(12):
            u=l*j/11; zz=z-u; k=1-.45*min(1,u/max(.3,L)); pt=p.copy(); pt.z=max(.02+.02*r.random(),zz); over=max(0,.03-zz); pt+=d*(.05*math.sin(min(1,u/.3)*pi/2)+over*.85)+sd*((-x)*.075*(1-k)*-1+.012*math.sin(u*14+i)); q.append(tuple(pt))
        H.append((q,False))
    o=SP.curves(H,.0016,m,'beard',1); ob=link(bpy.data.objects.new('beard',o)); return ob
